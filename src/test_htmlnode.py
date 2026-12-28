import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node1 = HTMLNode(
            tag = "div",
            value = "hello",
            props = {"class": "greeting"},
        )
        self.assertEqual(node1.props_to_html(), '"class"= "greeting",')

    def test_empty(self):
        node1 = HTMLNode(
            tag = "div",
            value = "hello",
            props = None,
        )
        self.assertEqual(node1.props_to_html(), "")

    def test_MissingNode(self):
        node1 = HTMLNode(
            tag = "div",
            value = None,
            props = {"class": "greeting"},
        )
        self.assertIsNone(node1.value)

class TestLeafNode(unittest.TestCase):
    def test_leaftoHTML(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaftoHTML_props(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a"href"= "https://www.google.com",>Click me!</a>')

    def test_valueError(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

class TestParentNode(unittest.TestCase):
    def test_toHTMLwithchildren(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_multiplechildren(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "Italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<p><b>Bold text</b>Normal text<i>Italic text</i>Normal text</p>"
        )

    def test_to_html_with_multiple_nested_children(self):
        inner = ParentNode("span", [LeafNode("b", "one"), LeafNode(None, "two")])
        node = ParentNode(
            "div",
            [
                inner,
                LeafNode("i", "three"),
                ParentNode("p", [LeafNode(None, "four")]),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<div><span><b>one</b>two</span><i>three</i><p>four</p></div>",
        )

if __name__ == "__main__":
    unittest.main()