import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(
            tag="a",
            value="google.com",
            props={"href": "https://www.google.com", "target": "_blank"},
        )
        node1 = HTMLNode(tag="div", children=[HTMLNode(tag="p", value="Hello")])
        node2 = HTMLNode(tag="img", props={"src": "image.jpg", "alt": "Image"})

        self.assertEqual(
            node.props_to_html(), ' href="https://www.google.com" target="_blank"'
        )
        self.assertEqual(node1.props_to_html(), "")
        self.assertEqual(node2.props_to_html(), ' src="image.jpg" alt="Image"')


if __name__ == "__main__":
    unittest.main()
