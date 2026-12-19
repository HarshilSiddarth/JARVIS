import unittest

from jarvis.intent_router import IntentRouter


class TestIntentRouter(unittest.TestCase):

    def setUp(self):
        self.router = IntentRouter()

    def test_greeting(self):
        result = self.router.route("Hello Jarvis")

        self.assertEqual(result["intent"], "greeting")

    def test_how_are_you(self):
        result = self.router.route("How are you?")

        self.assertEqual(result["intent"], "how_are_you")

    def test_time_request(self):
        result = self.router.route("What time is it?")

        self.assertEqual(result["intent"], "time")

    def test_remember_old_format(self):
        result = self.router.route(
            "remember language = Python"
        )

        self.assertEqual(result["intent"], "remember")
        self.assertEqual(result["key"], "language")
        self.assertEqual(result["value"], "Python")

    def test_remember_natural_language(self):
        result = self.router.route(
            "Remember that my favourite language is Python"
        )

        self.assertEqual(result["intent"], "remember")
        self.assertEqual(result["key"], "favorite_language")
        self.assertEqual(result["value"], "Python")

    def test_recall_old_format(self):
        result = self.router.route("recall language")

        self.assertEqual(result["intent"], "recall")
        self.assertEqual(result["key"], "language")

    def test_recall_natural_language(self):
        result = self.router.route(
            "What is my favourite language?"
        )

        self.assertEqual(result["intent"], "recall")
        self.assertEqual(result["key"], "favorite_language")

    def test_list_memory(self):
        result = self.router.route("Show memory")

        self.assertEqual(result["intent"], "list_memory")

    def test_forget_memory(self):
        result = self.router.route("Forget favorite_language")

        self.assertEqual(result["intent"], "forget")
        self.assertEqual(result["key"], "favorite_language")

    def test_unknown_command(self):
        result = self.router.route("Open the moon")

        self.assertEqual(result["intent"], "unknown")

    def test_empty_input(self):
        result = self.router.route("")

        self.assertEqual(result["intent"], "empty")

    def test_invalid_remember(self):
        result = self.router.route("remember")

        self.assertEqual(
            result["intent"],
            "invalid_remember"
        )

    def test_remember_without_value(self):
        result = self.router.route(
            "remember that my favourite language is"
        )

        self.assertEqual(
            result["intent"],
            "invalid_remember"
        )

    def test_empty_recall_key(self):
        result = self.router.route("recall ")

        self.assertEqual(result["intent"], "recall")
        self.assertEqual(result["key"], "")
    def test_empty_forget_key(self):
        result = self.router.route("forget ")

        self.assertEqual(result["intent"], "forget")
        self.assertEqual(result["key"], "")

if __name__ == "__main__":
    unittest.main()