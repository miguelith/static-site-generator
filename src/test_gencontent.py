import unittest

from gencontent import extract_title


class TestGenContent(unittest.TestCase):
    def test_extract_title(self):
        markdown = "fluff\n\n# Hi\n"
        title = extract_title(markdown)
        self.assertEqual("Hi", title)

    def test_extract_title_no_h1(self):
        markdown = "fluff"
        with self.assertRaises(ValueError):
            extract_title(markdown)

    def test_extract_title_no_h2(self):
        markdown = "## fluff"
        with self.assertRaises(ValueError):
            extract_title(markdown)
