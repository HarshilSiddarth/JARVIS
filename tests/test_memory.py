import tempfile
import unittest
from pathlib import Path

from jarvis.memory import MemoryStore

class TestMemoryStore(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        memory_path = Path(self.temp_dir.name) / "memory.json"
        self.memory = MemoryStore(memory_path)

    def test_remember_and_recall(self):
        self.memory.remember("language", "Python")

        self.assertEqual(
            self.memory.recall("language"),
            "Python"
        )

    def test_memory_persists_after_reload(self):
        self.memory.remember("editor", "VS Code")

        new_memory = MemoryStore(self.memory.path)

        self.assertEqual(
            new_memory.recall("editor"),
            "VS Code"
        )

    def test_forget_memory(self):
        self.memory.remember("temporary", "test")

        self.assertTrue(self.memory.forget("temporary"))
        self.assertIsNone(self.memory.recall("temporary"))

    def test_rejects_empty_key_or_value(self):
        with self.assertRaises(ValueError):
            self.memory.remember("", "Python")

        with self.assertRaises(ValueError):
            self.memory.remember("language", "")

if __name__ == "__main__":
    unittest.main()