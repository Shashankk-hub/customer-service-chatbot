import unittest

from chatbot import FALLBACK, get_response


class ChatbotTests(unittest.TestCase):
    def test_greeting(self):
        self.assertIn("Hello", get_response("Hello there"))

    def test_order_status(self):
        self.assertIn("order or tracking number", get_response("Where is my order"))

    def test_refund(self):
        self.assertIn("5-7 business days", get_response("I want a refund"))

    def test_empty_message(self):
        self.assertIn("type a message", get_response(""))

    def test_fallback(self):
        self.assertEqual(FALLBACK, get_response("quantum banana"))


if __name__ == "__main__":
    unittest.main()
