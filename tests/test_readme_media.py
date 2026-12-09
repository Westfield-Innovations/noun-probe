"""Every GIF the README links exists in the repository and stays small."""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIMIT_BYTES = 3_000_000
PATTERN = re.compile(
    r"https://raw\.githubusercontent\.com/Westfield-Innovations/noun-probe/main/(docs/media/[^)\s]+\.gif)"
)


class ReadmeMediaTests(unittest.TestCase):
    def test_readme_media(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        paths = PATTERN.findall(readme)
        self.assertTrue(paths, "README links no GIF")
        for path in paths:
            gif = ROOT / path
            self.assertTrue(gif.is_file(), f"{path} is missing")
            self.assertLessEqual(gif.stat().st_size, LIMIT_BYTES, f"{path} is too big")


if __name__ == "__main__":
    unittest.main()
