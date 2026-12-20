class ConversationMemory:

    def __init__(self, max_messages=10):
        self.max_messages = max_messages
        self.history = []

    def add_message(self, role, message):

        if role not in {"user", "assistant"}:
            raise ValueError("Invalid role.")

        if not isinstance(message, str) or not message.strip():
            raise ValueError("Message cannot be empty.")

        entry = {
            "role": role,
            "message": message.strip()
        }

        self.history.append(entry)

        # Maintain the maximum history limit
        if len(self.history) > self.max_messages:
            self.history.pop(0)

    def get_history(self):
        return self.history.copy()

    def get_recent_messages(self, count=5):
        if count <= 0:
            return []

        return self.history[-count:]

    def clear(self):
        self.history.clear()