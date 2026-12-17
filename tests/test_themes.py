from __future__ import annotations

import subprocess
import unittest
from unittest import mock

from kitty_markdown_viewer.themes import detect_schema


def detect_with_background(color: str) -> str:
    stdout = f"foreground              #808080\nbackground              {color}\ncursor                  #808080\n"
    result = subprocess.CompletedProcess(args=[], returncode=0, stdout=stdout)
    with mock.patch("subprocess.run", return_value=result):
        return detect_schema()


class DetectSchemaTests(unittest.TestCase):
    def test_light_kitty_background_selects_light(self) -> None:
        self.assertEqual(detect_with_background("#ffffff"), "light")

    def test_dark_kitty_background_selects_dark(self) -> None:
        self.assertEqual(detect_with_background("#11111b"), "dark")


if __name__ == "__main__":
    unittest.main()
