from jarvis.memory import MemoryStore

class JarvisAssistant:

    def __init__(self, memory_store=None):
        self.memory = (
            memory_store
            if memory_store is not None
            else MemoryStore()
        )

    def respond(self, user_text):

        raw = user_text.strip()
        command = raw.lower()

        if not raw:
            return "Please enter a command."

        if command in {"help", "/help"}:
            return (
                "Available commands:\n"
                "remember <key> = <value>\n"
                "recall <key>\n"
                "list memory\n"
                "forget <key>\n"
                "exit"
            )

        if command.startswith("remember "):

            payload = raw[len("remember "):]

            if "=" not in payload:
                return "Use: remember <key> = <value>"

            key, value = payload.split("=", 1)

            try:
                self.memory.remember(key, value)
            except ValueError as exc:
                return str(exc)

            return f"Saved locally: {key.strip()}."

        if command.startswith("recall "):

            key = raw[len("recall "):].strip()

            if not key:
                return "Please provide a memory key."

            value = self.memory.recall(key)

            if value is None:
                return f"I don't remember '{key}'."

            return f"{key}: {value}"

        if command == "list memory":

            saved = self.memory.all()

            if not saved:
                return "Your memory is currently empty."

            entries = [
                f"- {key}: {value}"
                for key, value in saved.items()
            ]

            return "Saved memory:\n" + "\n".join(entries)

        if command.startswith("forget "):

            key = raw[len("forget "):].strip()

            if not key:
                return "Please provide a memory key."

            if self.memory.forget(key):
                return f"Forgot '{key}'."

            return f"No memory found for '{key}'."

        return "I don't understand that command yet. Type 'help'."