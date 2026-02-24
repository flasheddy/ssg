import unittest

from block_to_block_type import BlockType, block_to_block_type


class TestBlockToBlockType(unittest.TestCase):
    def test_block_to_block_type_heading(self):
        block_type = block_to_block_type("# This is a deading")
        block_type1 = block_to_block_type("###### This is a heading")
        block_type2 = block_to_block_type("######## This is a heading")
        block_type3 = block_to_block_type("#####  This is a heading")
        self.assertEqual(block_type, BlockType.HEADING)
        self.assertEqual(block_type1, BlockType.HEADING)
        self.assertNotEqual(block_type2, BlockType.HEADING)
        self.assertEqual(block_type3, BlockType.HEADING)

    def test_block_to_block_type_code(self):
        block_type = block_to_block_type("```\nprint('Hello, World!')\n```")
        self.assertEqual(block_type, BlockType.CODE)

    def test_block_to_block_type_quote(self):
        block_type = block_to_block_type("> This is a quote")
        block_type1 = block_to_block_type(
            "> This is a quote\n> This is another quote\n"
        )
        block_type2 = block_to_block_type("> This is a quote\n This is another quote")
        self.assertEqual(block_type, BlockType.QUOTE)
        self.assertEqual(block_type1, BlockType.QUOTE)
        self.assertNotEqual(block_type2, BlockType.QUOTE)

    def test_block_to_block_type_unordered_list(self):
        block_type = block_to_block_type("- This is an unordered list")
        block_type1 = block_to_block_type(
            "- This is an unordered list\n- This is another unordered list"
        )
        block_type2 = block_to_block_type(
            "- This is an unordered list\n This is another unordered list"
        )
        self.assertEqual(block_type, BlockType.UNORDERED_LIST)
        self.assertEqual(block_type1, BlockType.UNORDERED_LIST)
        self.assertNotEqual(block_type2, BlockType.UNORDERED_LIST)

    def test_block_to_block_type_ordered_list(self):
        block_type = block_to_block_type("1. This is an unordered list")
        block_type1 = block_to_block_type(
            "1. This is an unordered list\n2. This is another unordered list"
        )
        block_type2 = block_to_block_type(
            "1. This is an unordered list\n This is another unordered list"
        )
        self.assertEqual(block_type, BlockType.ORDERED_LIST)
        self.assertEqual(block_type1, BlockType.ORDERED_LIST)
        self.assertNotEqual(block_type2, BlockType.ORDERED_LIST)

    def test_block_to_block_type_paragraph(self):
        block_type = block_to_block_type("This is a paragraph")
        self.assertEqual(block_type, BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()
