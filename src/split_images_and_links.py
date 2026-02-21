from extract_links import extract_markdown_images, extract_markdown_links
from textnode import TextNode, TextType


def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        text = node.text
        links = extract_markdown_links(text)
        current_nodes = []
        for anchor_text, url in links:
            sections = text.split(f"[{anchor_text}]({url})", 1)
            current_nodes.append(TextNode(sections[0], TextType.TEXT))
            current_nodes.append(TextNode(anchor_text, TextType.LINK, url))
            text = sections[-1]
        if text:
            current_nodes.append(TextNode(text, TextType.TEXT))
        new_nodes.extend(current_nodes)

    return new_nodes


def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        text = node.text
        img_urls = extract_markdown_images(text)
        current_nodes = []
        for alt_text, url in img_urls:
            sections = text.split(f"![{alt_text}]({url})", 1)
            current_nodes.append(TextNode(sections[0], TextType.TEXT))
            current_nodes.append(TextNode(alt_text, TextType.IMAGE, url))
            text = sections[-1]
        if text:
            current_nodes.append(TextNode(text, TextType.TEXT))
        new_nodes.extend(current_nodes)

    return new_nodes
