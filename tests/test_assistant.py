import tempfile
import unittest

from pathlib import Path

from jarvis.assistant import JarvisAssistant
from jarvis.memory import MemoryStore


class TestJarvisAssistant(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()

        memory_path = Path(self.temp_dir.name) / "memory.json"

        self.memory = MemoryStore(memory_path)
        self.assistant = JarvisAssistant(self.memory)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_greeting(self):
        response = self.assistant.respond("Hello Jarvis")
        self.assertIn("Hello", response)

    def test_remember_and_recall(self):
        self.assistant.respond(
            "Remember that my favourite language is Python"
        )

        response = self.assistant.respond(
            "What is my favourite language?"
        )

        self.assertIn("Python", response)

    def test_list_memory(self):
        self.assistant.respond(
            "remember favorite_language = Python"
        )

        response = self.assistant.respond("Show memory")

        self.assertIn("favorite_language", response)
        self.assertIn("Python", response)

    def test_forget_memory(self):
        self.assistant.respond(
            "remember favorite_language = Python"
        )

        self.assistant.respond("forget favorite_language")

        self.assertIsNone(
            self.memory.recall("favorite_language")
        )

    def test_unknown_command(self):
        response = self.assistant.respond("random command")

        self.assertIn("not sure", response.lower())

    def test_empty_input(self):
        response = self.assistant.respond("")

        self.assertIn("Please enter", response)


if __name__ == "__main__":
    unittest.main()