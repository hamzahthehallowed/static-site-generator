import unittest
from textnode import TextNode, TextType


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


if __name__ == "__main__":
    unittest.main()