#!/usr/bin/env python3
"""Check canonical URLs, internal links and the required Rasputin links.

Parse the minified output to check routes and cross-page fragments.
Run from the repo root after `hugo --minify --gc`.
"""

from __future__ import annotations

import json
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit

PUBLIC = Path("public")
SITE = "https://geekdojo.com/"

SECTION_PATHS = (
    "",
    "story/",
    "adoption/",
    "adoption/first-prompt/",
    "adoption/project-context/",
    "adoption/issue-workflow/",
    "adoption/independent-review/",
    "adoption/feature-coordination/",
    "adoption/epic-planning/",
    "start/",
    "first-product/",
    "docs/",
    "articles/",
    "articles/csv-review/",
    "articles/priorities/",
    "company-of-one/",
    "ai-wrote-the-fix/",
)
REQUIRED_PAGES = {
    "index.html",
    "about/index.html",
    *(f"developing-with-ai/{path}index.html" for path in SECTION_PATHS),
}

RASPUTIN_URLS = (
    "https://rasputin.geekdojo.com/",
    "https://rasputin.geekdojo.com/docs/",
    "https://rasputin.geekdojo.com/learn/",
    "https://rasputin.geekdojo.com/devlog/",
)

LINK_PAGES = (
    "index.html",
    "about/index.html",
    "developing-with-ai/index.html",
    "developing-with-ai/company-of-one/index.html",
    "developing-with-ai/ai-wrote-the-fix/index.html",
)


def canonical_url(rel: str) -> str:
    if Path(rel).name == "index.html":
        rel = rel.removesuffix("index.html")
    return SITE + quote(rel)


class Page(HTMLParser):
    def __init__(self, path: Path):
        super().__init__()
        self.canonicals: list[str] = []
        self.links: set[str] = set()
        self.assets: set[str] = set()
        self.ids: set[str] = set()
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "link" and values.get("rel") == "canonical":
            self.canonicals.append(values.get("href"))
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "a" and values.get("href"):
            self.links.add(values["href"])
        elif values.get("href"):
            self.assets.add(values["href"])
        if values.get("src"):
            self.assets.add(values["src"])


def check_internal_links(pages: dict[str, Page], errors: list[str]) -> None:
    for rel, page in pages.items():
        base = canonical_url(rel)
        for link in sorted(page.links | page.assets):
            target = urlsplit(urljoin(base, link))
            if target.hostname not in ("geekdojo.com", "www.geekdojo.com"):
                continue
            dest = unquote(target.path).lstrip("/")
            if not target.path or target.path.endswith("/"):
                dest += "index.html"
            if not (PUBLIC / dest).is_file():
                errors.append(f"{rel}: missing link target {link}")
            elif target.fragment and dest in pages and unquote(target.fragment) not in pages[dest].ids:
                errors.append(f"{rel}: missing fragment {link}")


def main() -> int:
    errors: list[str] = []

    cfg_path = PUBLIC / "staticwebapp.config.json"
    if not cfg_path.is_file():
        errors.append(f"missing {cfg_path} (Hugo must copy static/staticwebapp.config.json)")
    else:
        try:
            cfg = json.loads(cfg_path.read_text())
        except json.JSONDecodeError as exc:
            errors.append(f"{cfg_path} is not JSON: {exc}")
        else:
            if cfg.get("trailingSlash") != "always":
                errors.append(
                    f"{cfg_path}: expected trailingSlash=always, got {cfg.get('trailingSlash')!r}"
                )

    # Keep required routes even when a build omits them. Scan the entire output,
    # including nested docs and pages that no other page links to.
    generated = {path.relative_to(PUBLIC).as_posix() for path in PUBLIC.rglob("*.html")}
    pages = {}
    for rel in sorted(REQUIRED_PAGES | generated):
        path = PUBLIC / rel
        if not path.is_file():
            errors.append(f"missing built page {path}")
            continue
        expected = canonical_url(rel)
        pages[rel] = Page(path)
        if pages[rel].canonicals != [expected]:
            errors.append(f"{path}: canonical {pages[rel].canonicals!r}, expected {expected!r}")

    check_internal_links(pages, errors)

    sitemap = PUBLIC / "sitemap.xml"
    if not sitemap.is_file():
        errors.append(f"missing {sitemap}")
    else:
        try:
            root = ET.parse(sitemap).getroot()
        except ET.ParseError as exc:
            errors.append(f"{sitemap}: invalid XML: {exc}")
        else:
            locations = {loc.text for loc in root.findall("{*}url/{*}loc")}
            for rel in pages:
                expected = canonical_url(rel)
                if expected not in locations:
                    errors.append(f"{sitemap}: missing <loc>{expected}</loc>")

    for rel in LINK_PAGES:
        if rel in pages:
            for url in RASPUTIN_URLS:
                if url not in pages[rel].links:
                    errors.append(f"{rel}: missing crawlable href {url}")

    if errors:
        print("canonical / Rasputin link check failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(
        f"ok: trailingSlash=always, {len(pages)} canonicals, "
        f"{len(LINK_PAGES)} pages each link {len(RASPUTIN_URLS)} Rasputin URLs"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
