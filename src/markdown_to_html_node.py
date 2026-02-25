from block_to_block_type import BlockType, block_to_block_type
from htmlnode import ParentNode
from markdown_to_blocks import markdown_to_blocks
from text_to_textnodes import text_to_textnodes
from textnode import TextNode, TextType
from textnode_to_htmlnode import text_node_to_html_node


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    html_nodes = []
    for block in blocks:
        html_node = block_to_html_node(block)
        html_nodes.append(html_node)

    return ParentNode("div", html_nodes)


def block_to_html_node(block):
    block_type = block_to_block_type(block)
    match block_type:
        case BlockType.QUOTE:
            return quote_to_node(block)
        case BlockType.UNORDERED_LIST:
            return ParentNode("ul", list_to_nodes(block))
        case BlockType.ORDERED_LIST:
            return ParentNode("ol", list_to_nodes(block))
        case BlockType.CODE:
            return code_to_node(block)
        case BlockType.HEADING:
            return heading_to_node(block)
        case BlockType.PARAGRAPH:
            return paragraph_to_node(block)


def quote_to_node(block):
    raw_lines = block.split("\n")
    lines = []
    for raw_line in raw_lines:
        line = raw_line.lstrip()
        if line.startswith(">"):
            if line[1:].startswith(" "):
                lines.append(line[2:])
            else:
                lines.append(line[1:])
    text = "\n".join(lines) + "\n"
    return ParentNode("blockquote", text_to_children(text))


def list_to_nodes(block):
    raw_lines = block.split("\n")
    nodes = []
    for raw_line in raw_lines:
        if raw_line.lstrip():
            sections = raw_line.lstrip().split(" ", 1)
            line = sections[1] if len(sections) > 1 else ""
            li_node = ParentNode("li", text_to_children(line))
            nodes.append(li_node)
    return nodes


def code_to_node(block):
    raw_lines = block.split("\n")
    lines = []
    for i in range(1, len(raw_lines) - 1):
        if raw_lines[i].strip():
            lines.append(raw_lines[i].strip())
    text = "\n".join(lines) + "\n"
    textnode = TextNode(text, TextType.TEXT)
    leafnode = text_node_to_html_node(textnode)
    return ParentNode("pre", [ParentNode("code", [leafnode])])


def heading_to_node(block):
    num_hash = len(block) - len(block.lstrip("#"))
    text = block[num_hash:].strip()
    return ParentNode(f"h{num_hash}", text_to_children(text))


def paragraph_to_node(block):
    raw_lines = block.split("\n")
    lines = []
    for raw_line in raw_lines:
        line = raw_line.strip()
        lines.append(line)
    text = " ".join(lines)
    return ParentNode("p", text_to_children(text))


def text_to_children(text):
    textnodes = text_to_textnodes(text)
    leaf_nodes = []
    for textnode in textnodes:
        if textnode.text and textnode.text.strip():
            leaf_nodes.append(text_node_to_html_node(textnode))
    return leaf_nodes
