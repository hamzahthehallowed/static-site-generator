import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_url_eq(self):
        node = TextNode("Anchor test", TextType.LINK, "https://www.boot.dev")
        node2 = TextNode("Anchor test", TextType.LINK, "https://www.boot.dev")
        self.assertEqual(node, node2)

    def test_noteq(self):
        node = TextNode("This is bold text", TextType.BOLD)
        node2 = TextNode("This is italic text", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_url_none(self):
        node = TextNode("Anchor", TextType.LINK)
        self.assertIsNone(node.url)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_textLink(self):
        node = TextNode("Visit Boot.dev", TextType.LINK, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.props, {"href": "https://www.boot.dev"})

    def test_textImage(self):
        expected_props = {
            "src": "https://example.com/dog.png",
            "alt": "a cute dog",
        }
        node = TextNode("a cute dog", TextType.IMAGE, "https://example.com/dog.png")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, expected_props)


if __name__ == "__main__":
    unittest.main()