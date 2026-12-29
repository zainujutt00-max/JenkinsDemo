import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestWebsite(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / "index.html").read_text(encoding="utf-8")

    def test_has_heading(self):
        self.assertIn("<h1>", self.html)

    def test_links_assets(self):
        for name in ("style.css", "script.js"):
            self.assertIn(name, self.html)
            self.assertTrue((ROOT / name).exists())


if __name__ == "__main__":
    unittest.main()
