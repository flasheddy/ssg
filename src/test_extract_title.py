import unittest

from extract_title import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_extract_no_title(self):
        title = extract_title("## This is a subtitle")
        self.assertRaises(Exception, extract_title, title)

    def test_extract_title(self):
        title = extract_title("# This is a title")
        self.assertEqual(title, "This is a title")

    def test_extract_title_with_multiple_lines(self):
        title = extract_title("# This is a title\n\n## This is a subtitle")
        self.assertEqual(title, "This is a title")
