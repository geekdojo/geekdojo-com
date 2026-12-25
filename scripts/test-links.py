"""Exercise the link checker against disposable copies of the built site."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

CHECKER = Path(__file__).resolve().with_name("check-canonical-and-rasputin-links.py")


class LinkChecks(unittest.TestCase):
    def test_route_and_fragment_failures(self):
        with tempfile.TemporaryDirectory() as tmp:
            public = Path(tmp) / "public"
            shutil.copytree(CHECKER.parent.parent / "public", public)
            home = public / "index.html"
            html = home.read_text(encoding="utf-8")
            for target, expected in (
                ("/developing-with-ai/docs/#board", None),
                ("/developing-with-ai/missing/", "missing link target"),
                ("/developing-with-ai/docs/#missing", "missing fragment"),
                ("#missing", "missing fragment"),
            ):
                with self.subTest(target=target):
                    home.write_text(html + f'<a href="{target}">Test</a>', encoding="utf-8")
                    result = subprocess.run([sys.executable, CHECKER], cwd=tmp, capture_output=True,
                                            text=True, timeout=30)
                    self.assertEqual(result.returncode, 1 if expected else 0, result.stderr)
                    if expected:
                        self.assertIn(f"index.html: {expected} {target}", result.stderr)


if __name__ == "__main__":
    unittest.main()
