import unittest

from textnode import TextNode, TextType
from textnode_to_htmlnode import text_node_to_html_node


class TestTextNodeToHTMLNode(unittest.TestCase):
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("This is a bold text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.to_html(), "<b>This is a bold text node</b>")

    def test_italic(self):
        node = TextNode("This is an italic text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.to_html(), "<i>This is an italic text node</i>")

    def test_code(self):
        node = TextNode("This is a code text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.to_html(), "<code>This is a code text node</code>")

    def test_link(self):
        node = TextNode(
            "This is a link text node", TextType.LINK, url="https://example.com"
        )
        html_node = text_node_to_html_node(node)
        self.assertEqual(
            html_node.to_html(),
            '<a href="https://example.com">This is a link text node</a>',
        )

    # Need to handle self closing tags like image specifically
    # def test_image(self):
    #     node = TextNode(
    #         "This is an image text node",
    #         TextType.IMAGE,
    #         url="https://example.com/image.jpg",
    #     )
    #     html_node = text_node_to_html_node(node)
    #     self.assertEqual(
    #         html_node.to_html(),
    #         '<img src="https://example.com/image.jpg" alt="This is an image text node">',
    #     )


if __name__ == "__main__":
    unittest.main()
