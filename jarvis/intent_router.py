import re


class IntentRouter:
    @staticmethod
    def normalize_key(key):
        key = key.strip().lower().replace(" ", "_")

        if key.startswith("my_"):
            key = key[3:]

        key = key.replace("favourite", "favorite")

        return key

    def route(self, user_text):

        text = user_text.strip()
        command = text.lower()

        if not command:
            return {"intent": "empty"}

        # Help
        if command in {"help", "/help"}:
            return {"intent": "help"}

        # Greetings
        greetings = [
            "hello",
            "hi",
            "hey",
            "hello jarvis",
            "hi jarvis",
            "hey jarvis"
        ]

        if command in greetings:
            return {"intent": "greeting"}

        # General conversation
        if command in {
            "how are you",
            "how are you jarvis",
            "how are you?"
        }:
            return {"intent": "how_are_you"}

        # Time request
        if any(phrase in command for phrase in [
            "what time is it",
            "tell me the time",
            "current time"
        ]):
            return {"intent": "time"}

        # Remember: existing command format
        if command.startswith("remember "):

            payload = text[len("remember "):]

            if "=" in payload:
                key, value = payload.split("=", 1)

                return {
                    "intent": "remember",
                    "key": key.strip(),
                    "value": value.strip()
                }

            # Natural language remember format
            match = re.match(
                r"remember that (.+?) is (.+)",
                text,
                re.IGNORECASE
            )

            if match:
                return {
                    "intent": "remember",
                    "key": self.normalize_key(match.group(1)),
                    "value": match.group(2).strip()
                }

            return {"intent": "invalid_remember"}

        # Recall
        if command.startswith("recall "):

            key = text[len("recall "):].strip()

            return {
                "intent": "recall",
                "key": key
            }

        # Natural language recall
        match = re.match(
            r"what is my (.+?)[?]?$",
            text,
            re.IGNORECASE
        )

        if match:
            key = self.normalize_key(match.group(1))

            return {
                "intent": "recall",
                "key": key
            }   

        # List memory
        if command in {
            "list memory",
            "show memory",
            "what do you remember"
        }:
            return {"intent": "list_memory"}

        # Forget memory
        if command.startswith("forget "):

            key = text[len("forget "):].strip()

            return {
                "intent": "forget",
                "key": key
            }

        # Unknown command
        return {"intent": "unknown"}
    