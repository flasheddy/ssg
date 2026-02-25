class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        if self.props:
            return " " + " ".join(
                [f'{key}="{value}"' for key, value in self.props.items()]
            )
        return ""

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"


class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        # Void tags don't have inner HTML/text
        void_tags = ["img", "br", "hr", "meta", "link", "input"]

        if self.tag is None:
            if self.value is None:
                raise ValueError("All leaf nodes must have a value")
            return self.value

        if self.tag in void_tags:
            # For void elements, values must be None or empty; we ignore it either way
            return f"<{self.tag}{self.props_to_html()}>"

        if self.value is None:
            raise ValueError("All leaf nodes must have a value")

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"


class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if not self.tag:
            raise ValueError("All parent nodes must have a tag")
        if not self.children:
            raise ValueError("All parent nodes must have children")
        return f"<{self.tag}{self.props_to_html()}>{''.join([child.to_html() for child in self.children])}</{self.tag}>"
