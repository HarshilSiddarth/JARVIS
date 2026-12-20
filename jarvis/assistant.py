from datetime import datetime

from jarvis.memory import MemoryStore
from jarvis.intent_router import IntentRouter
from jarvis.conversation_memory import ConversationMemory


class JarvisAssistant:

    def __init__(self, memory_store=None):
        self.memory = (
            memory_store
            if memory_store is not None
            else MemoryStore()
        )

        self.router = IntentRouter()
        self.conversation = ConversationMemory()

    def respond(self, user_text):

        result = self.router.route(user_text)

        intent = result["intent"]

        # Handle empty input
        if intent == "empty":
            return "Please enter something."

        # Store user's message
        self.conversation.add_message("user", user_text)

        # Generate assistant response
        response = self._process_command(result)

        # Store assistant's response
        self.conversation.add_message("assistant", response)

        return response

    def _process_command(self, result):

        intent = result["intent"]

        # Help
        if intent == "help":
            return (
                "Here are some things I can do:\n"
                "Say hello to me.\n"
                "Ask me the time.\n"
                "Remember information.\n"
                "Recall saved information.\n"
                "Show or forget memory."
            )

        # Greeting
        if intent == "greeting":
            return "Hello! Nice to hear from you."

        # General conversation
        if intent == "how_are_you":
            return "I'm doing great! All systems are running smoothly."

        # Time
        if intent == "time":
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}."

        # Remember
        if intent == "remember":

            key = result["key"]
            value = result["value"]

            try:
                self.memory.remember(key, value)
            except ValueError as exc:
                return str(exc)

            return f"I've remembered that your {key} is {value}."

        # Invalid remember command
        if intent == "invalid_remember":
            return "Please tell me what you want me to remember."

        # Recall
        if intent == "recall":

            key = result["key"]

            if not key:
                return "Please specify what you want me to recall."

            value = self.memory.recall(key)

            if value is None:
                return f"I don't remember {key}."

            return f"Your {key} is {value}."

        # List memory
        if intent == "list_memory":

            saved = self.memory.all()

            if not saved:
                return "Your memory is currently empty."

            entries = [
                f"{key}: {value}"
                for key, value in saved.items()
            ]

            return "Here is what I remember:\n" + "\n".join(entries)

        # Forget memory
        if intent == "forget":

            key = result["key"]

            if not key:
                return "Please specify what you want me to forget."

            if self.memory.forget(key):
                return f"I've forgotten {key}."

            return f"I couldn't find {key} in my memory."

        # Unknown command
        return "I'm not sure how to respond to that yet."