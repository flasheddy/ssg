from split_images_and_links import split_nodes_image, split_nodes_link
from split_nodes_delimiter import split_nodes_delimiter
from textnode import TextNode, TextType


def text_to_textnodes(text):
    node = TextNode(text, TextType.TEXT)
    nodes_plus_bold = split_nodes_delimiter([node], "**", TextType.BOLD)
    nodes_plus_italic = split_nodes_delimiter(nodes_plus_bold, "_", TextType.ITALIC)
    nodes_plus_code = split_nodes_delimiter(nodes_plus_italic, "`", TextType.CODE)
    nodes_plus_imgs = split_nodes_image(nodes_plus_code)
    new_nodes = split_nodes_link(nodes_plus_imgs)
    return new_nodes
