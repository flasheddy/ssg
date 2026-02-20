from textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        split_texts = node.text.split(delimiter)

        # Check if the delimiter is properly matched
        if len(split_texts) % 2 == 0:
            raise Exception("A matching delimiter was not found")

        # Check if the text is split
        if len(split_texts) == 1:
            new_nodes.append(node)
        else:
            current_nodes = []
            for i, text in enumerate(split_texts):
                if i % 2 == 0:
                    current_nodes.append(TextNode(text, TextType.TEXT))
                    continue
                current_nodes.append(TextNode(text, text_type))
            new_nodes.extend(current_nodes)

    return new_nodes
