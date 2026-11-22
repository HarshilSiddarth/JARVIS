import unittest
from unittest.mock import Mock

from jarvis.speech import SpeechService

class TestSpeechService(unittest.TestCase):

    def setUp(self):
        self.engine = Mock()
        self.speech = SpeechService(engine=self.engine)

    def test_speak_text(self):

        self.speech.speak("Hello Jarvis")

        self.engine.say.assert_called_once_with("Hello Jarvis")
        self.engine.runAndWait.assert_called_once()

    def test_empty_text_is_ignored(self):

        self.speech.speak("   ")

        self.engine.say.assert_not_called()
        self.engine.runAndWait.assert_not_called()

if __name__ == "__main__":
    unittest.main()