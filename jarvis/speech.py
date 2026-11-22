import win32com.client


class SpeechService:

    def __init__(self, rate=175, volume=100, engine=None):

        self.engine = (
            engine
            if engine is not None
            else win32com.client.Dispatch("SAPI.SpVoice")
        )

        self.engine.Rate = 0  # Normal speaking speed
        self.engine.Volume = max(0, min(volume, 100))

    def speak(self, text):

        if not isinstance(text, str):
            raise TypeError("Speech input must be a string.")

        text = text.strip()

        if not text:
            return

        self.engine.Speak(text)