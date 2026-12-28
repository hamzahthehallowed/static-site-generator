
class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("This has not been implemented.")

    def props_to_html(self):
        output = ""
        if not self.props:
            return ""
        else:
            for key, value in self.props.items():
                output += f'"{key}"= "{value}",'

        return output

    def __repr__(self):
        return f"HTMLNode {self.tag}, {self.value}, children: {self.children}, {self.props}"

class LeafNode(HTMLNode):

    def __init__(self, tag=None, value=None, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value == None:
            raise ValueError("All leaf nodes must have a value")

        if self.tag == None:
            return self.value

        return f'<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>'

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"

class ParentNode(HTMLNode):

    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):

        if self.tag is None:
            raise ValueError("Object does not have a tag")

        if self.children is None:
            raise ValueError("Object does not have any children")

        child = ""
        for c in self.children:
            child += c.to_html()

        return f'<{self.tag}{self.props_to_html()}>{child}</{self.tag}>'