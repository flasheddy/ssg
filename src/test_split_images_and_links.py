import unittest

from split_images_and_links import split_nodes_image, split_nodes_link
from textnode import TextNode, TextType


class TestSplitNodesLink(unittest.TestCase):
    def test_split_nodes_link(self):
        node = TextNode(
            "This is text with link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"
                ),
            ],
        )

    def text_split_nodes_without_link(self):
        node = TextNode("This is text without link", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertEqual(new_nodes, [node])


class TestSplitNodesImage(unittest.TestCase):
    def test_split_nodes_image(self):
        node = TextNode(
            "This is text with images ![alt text](https://www.boot.dev/image.png) and ![another alt text](https://www.youtube.com/image.png) plus some text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with images ", TextType.TEXT),
                TextNode("alt text", TextType.IMAGE, "https://www.boot.dev/image.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "another alt text",
                    TextType.IMAGE,
                    "https://www.youtube.com/image.png",
                ),
                TextNode(" plus some text", TextType.TEXT),
            ],
        )


if __name__ == "__main__":
    unittest.main()
