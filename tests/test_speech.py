import unittest
from unittest.mock import Mock

from jarvis.speech import SpeechService


class TestSpeechService(unittest.TestCase):

    def setUp(self):
        self.engine = Mock()
        self.speech = SpeechService(engine=self.engine)

    def test_speak_text(self):

        self.speech.speak("Hello Jarvis")

        self.engine.Speak.assert_called_once_with("Hello Jarvis")

    def test_empty_text_is_ignored(self):

        self.speech.speak("   ")

        self.engine.Speak.assert_not_called()

    def test_non_string_input_raises_error(self):

        with self.assertRaises(TypeError):
            self.speech.speak(123)


if __name__ == "__main__":
    unittest.main()