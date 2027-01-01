"""Exercise page layouts and the link checker in disposable copies of the site."""

from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

CHECKER = Path(__file__).resolve().with_name("check-canonical-and-rasputin-links.py")


class LayoutChecks(unittest.TestCase):
    def test_founder_film_release_and_preview(self):
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            source = CHECKER.parent.parent
            for folder in ("assets", "content", "data", "layouts", "static"):
                shutil.copytree(source / folder, site / folder)
            config = re.sub(r'(?m)^\s*founderPreview = ".*"$', '', (source / "hugo.toml").read_text())
            poster = site / "assets/developing-with-ai/founder.webp"
            poster.unlink(missing_ok=True)

            def build(video_id):
                settings = f'founderVideoID = "{video_id}"\n  founderPreview = "http://127.0.0.1:1234/"'
                (site / "hugo.toml").write_text(re.sub(r'founderVideoID = ".*"', settings, config))
                return subprocess.run(["hugo", "--minify", "--panicOnWarning"], cwd=site,
                                      capture_output=True, text=True, timeout=60)

            root = site / "public/developing-with-ai"
            landing = root / "index.html"
            story = root / "story/index.html"
            hidden = build("")
            self.assertEqual(hidden.returncode, 0, hidden.stdout + hidden.stderr)
            self.assertIn("18 sessions by hand", landing.read_text())
            for page in (landing, story):
                self.assertNotIn("data-film-src", page.read_text())
                self.assertNotIn("127.0.0.1", page.read_text())

            missing = build("example1234")
            self.assertNotEqual(missing.returncode, 0)
            self.assertIn("approved poster", missing.stdout + missing.stderr)

            poster.write_bytes(b"test poster")
            enabled = build("example1234")
            self.assertEqual(enabled.returncode, 0, enabled.stdout + enabled.stderr)
            for page in (landing, story):
                html = page.read_text()
                self.assertEqual(html.count("class=film-cover"), 1)
                self.assertIn("class=film-watch href=https://youtu.be/example1234", html)
                self.assertIn("https://www.youtube-nocookie.com/embed/example1234", html)
                self.assertNotIn("127.0.0.1", html)
                self.assertNotIn("<iframe", html)
            self.assertNotIn("18 sessions by hand", landing.read_text())
            # Starting mid-video in the embedded player can leave a black frame.
            # Only the poster should opt in to inline playback.
            article = story.read_text()
            self.assertEqual(article.count("data-film-src="), 1)
            self.assertEqual(article.count("class=film-chapter"), 4)
            for seconds in (195, 322, 479, 528):
                self.assertIn(f'https://youtu.be/example1234?t={seconds}" target=_blank', article)
            self.assertNotIn("example1234", (root / "index.xml").read_text())

    def test_only_the_product_root_uses_the_landing_layout(self):
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            source = CHECKER.parent.parent
            shutil.copy2(source / "hugo.toml", site)
            for folder in ("assets", "content", "data", "layouts", "static"):
                shutil.copytree(source / folder, site / folder)

            # Follow the README. Deliberately leave out layout and any incoming links.
            route = Path("developing-with-ai/layout-regression")
            page = site / "content" / route / "_index.md"
            page.parent.mkdir()
            article = (
                "---\ntitle: A new evergreen article\noutputs: [HTML]\n---\n"
                "## Before you start\n\nThe article has its own body.\n"
            )
            page.write_text(article, encoding="utf-8")
            command = ["hugo", "--minify", "--panicOnWarning"]
            build = subprocess.run(command, cwd=site, capture_output=True, text=True, timeout=60)
            self.assertEqual(build.returncode, 0, build.stdout + build.stderr)
            public = site / "public"
            rendered = (public / route / "index.html").read_text(encoding="utf-8")
            self.assertIn("<h1>A new evergreen article</h1>", rendered)
            self.assertIn("The article has its own body.", rendered)
            self.assertRegex(rendered, r'href="?#before-you-start"?(?:\s|>)')
            landing = [path.relative_to(public).as_posix() for path in public.rglob("*.html")
                       if "ai-hero" in path.read_text(encoding="utf-8")]
            self.assertEqual(landing, ["developing-with-ai/index.html"])
            self.assertFalse((public / route / "index.xml").exists())
            feed = (public / "developing-with-ai/index.xml").read_text(encoding="utf-8")
            self.assertNotIn("A new evergreen article", feed)

            # Copying the product front matter into another section should fail at build time.
            page.write_text(article.replace("outputs:", "layout: landing\noutputs:"), encoding="utf-8")
            duplicate = subprocess.run(command, cwd=site, capture_output=True, text=True, timeout=60)
            self.assertNotEqual(duplicate.returncode, 0)
            self.assertIn("landing layout is reserved", duplicate.stdout + duplicate.stderr)


class Skills(HTMLParser):
    """Collect the visible directory links and the commands in each Usage disclosure."""

    def __init__(self, file):
        super().__init__()
        self.links = {}
        self.ids = set()
        self.domain = None
        self.domains = {}
        self.commands = {}
        self.key = self.href = None
        self.feed(file.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "tr" and "id" in attrs:
            self.domain = attrs["id"]
            self.domains[self.domain] = []
        if tag == "details" and attrs.get("id", "").startswith("usage-"):
            self.key = attrs["id"][6:]
            if self.key in self.commands:
                raise AssertionError("Duplicate Usage for " + self.key)
            self.commands[self.key] = []
        if tag == "a":
            self.href = attrs.get("href")

    def handle_endtag(self, tag):
        if tag == "tr":
            self.domain = None
        if tag == "details":
            self.key = None
        if tag == "a":
            self.href = None

    def handle_data(self, text):
        if self.key and text.startswith(("/", "$")):
            self.commands[self.key].append(text)
        if self.href and text in self.names:
            self.links.setdefault(text, []).append(self.href)
            if self.domain:
                self.domains[self.domain].append(text)

    names = json.loads((CHECKER.parent.parent / "data/ai_os_inventory.json").read_text())["skills"]


class LinkChecks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.public = Path(tmp.name) / "public"
        shutil.copytree(CHECKER.parent.parent / "public", self.public)

    def check_site(self, *errors):
        result = subprocess.run(
            [sys.executable, CHECKER], cwd=self.public.parent, capture_output=True,
            text=True, timeout=30,
        )
        self.assertEqual(result.returncode, 1 if errors else 0, result.stderr)
        for error in errors:
            self.assertIn(error, result.stderr)

    def test_route_and_fragment_failures(self):
        home = self.public / "index.html"
        html = home.read_text(encoding="utf-8")
        for target, expected in (
            ("/developing-with-ai/docs/#board", None),
            ("/developing-with-ai/missing/", "missing link target"),
            ("/developing-with-ai/docs/#missing", "missing fragment"),
            ("#missing", "missing fragment"),
        ):
            with self.subTest(target=target):
                home.write_text(html + f'<a href="{target}">Test</a>', encoding="utf-8")
                if expected:
                    self.check_site(f"index.html: {expected} {target}")
                else:
                    self.check_site()

    def test_skill_directory_leads_to_both_commands(self):
        docs = self.public / "developing-with-ai/docs"
        directory = Skills(docs / "skills/index.html")
        overview = (docs / "index.html").read_text()
        self.assertIn(f"Browse all {len(Skills.names)} skills", overview)
        self.assertCountEqual(directory.links.keys(), Skills.names)
        uses = []
        for file in docs.glob("*/index.html"):
            for name, commands in Skills(file).commands.items():
                uses.append(name)
                with self.subTest(skill=name):
                    self.assertEqual(commands, [prefix + "geekdojo-ai-os:" + name for prefix in ("/", "$")])
                    self.assertEqual(len(directory.links[name]), 1)
                    page, anchor = directory.links[name][0].split("#")
                    self.assertTrue(anchor)
                    self.assertEqual(self.public / page.lstrip("/") / "index.html", file)
        self.assertCountEqual(uses, Skills.names)

    def test_development_directory_follows_each_work_type_from_planning_to_closeout(self):
        docs = self.public / "developing-with-ai/docs"
        directory = Skills(docs / "skills/index.html")
        self.assertTrue({"software-development", "planning", "development", "closeout"} <= directory.ids)
        phases = {"-create": "planning", "": "development", "-close": "closing"}
        chapters = {name: Skills(docs / name / "index.html") for name in phases.values()}
        kinds = ("story", "bug", "feature", "epic")
        self.assertEqual(directory.domains["software-development"],
                         [f"dev-{kind}{suffix}" for kind in kinds for suffix in phases])
        for kind in kinds:
            with self.subTest(kind=kind):
                for suffix, chapter in phases.items():
                    skill = f"dev-{kind}{suffix}"
                    self.assertEqual(directory.links[skill], [f"/developing-with-ai/docs/{chapter}/#{skill}"])
                self.assertIn("create-" + kind, chapters["planning"].ids)
        self.assertIn("dev-issue", chapters["development"].ids)
        self.assertIn("dev-issue-close", chapters["closing"].ids)

    def test_docs_root_is_required(self):
        (self.public / "developing-with-ai/docs/index.html").unlink()
        self.check_site("missing built page public/developing-with-ai/docs/index.html")

    def test_brain_paths_in_reader_instructions(self):
        section = self.public / "developing-with-ai"
        retired = re.compile(r"\.ai-os/(?:knowledge/|templates/|examples/|recipes\b|[\w-]+\.(?:md|py)\b)")
        for page in section.rglob("index.html"):
            with self.subTest(page=page.relative_to(section)):
                self.assertEqual(retired.findall(page.read_text(encoding="utf-8")), [])
        for route, references in (
            ("docs/brain", ("index.md", "programs.md", "engineering/principles.md",
                            "decisions/", ".ai-os/preferences.json", "templates/setup-examples.md", "EXAMPLE-")),
            ("docs/setup", ("process/bootstrap.md", "products/dispatch.md", "templates/setup-examples.md")),
            ("first-product", ("scripts/verify.py --brain", "scripts/boards.py dispatch", "OWNER/practice-ai-os")),
            ("articles/csv-review", ("scripts/examples/expense.py", "scripts/recipes/regression.py")),
        ):
            page = (section / route / "index.html").read_text(encoding="utf-8")
            for reference in references:
                self.assertTrue(reference in page, f"{route} missing {reference}")

    def test_nested_page_discovery(self):
        # Deliberately outside the fixed routes. No incoming links are needed
        # for this page's canonical, sitemap entry and outgoing links to matter.
        route = "developing-with-ai/docs/test-links/example/"
        url = f"https://geekdojo.com/{route}"
        page = self.public / route / "index.html"
        page.parent.mkdir(parents=True)
        html = (
            f'<link rel="canonical" href="{url}">'
            '<h1 id="example">Example</h1><a href="../../#board">Board</a>'
        )
        page.write_text(html, encoding="utf-8")
        self.check_site(f"missing <loc>{url}</loc>")

        sitemap = self.public / "sitemap.xml"
        xml = sitemap.read_text(encoding="utf-8")
        sitemap.write_text(
            xml.replace("</urlset>", f"<url><loc>{url}</loc></url></urlset>"),
            encoding="utf-8",
        )
        self.check_site()
        page.write_text(
            html.replace(url, "https://geekdojo.com/")
            + '<a href="../../#missing">Board</a><img src="missing.png">',
            encoding="utf-8",
        )
        self.check_site(
            f"{route}index.html: canonical",
            f"{route}index.html: missing fragment ../../#missing",
            f"{route}index.html: missing link target missing.png",
        )

        page.write_text(html, encoding="utf-8")
        home = self.public / "index.html"
        original = home.read_text(encoding="utf-8")
        home.write_text(original + f'<a href="/{route}#example">Test</a>', encoding="utf-8")
        self.check_site()
        home.write_text(original + f'<a href="/{route}#missing">Test</a>', encoding="utf-8")
        self.check_site(f"index.html: missing fragment /{route}#missing")


if __name__ == "__main__":
    unittest.main()
