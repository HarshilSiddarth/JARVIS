from jarvis.assistant import JarvisAssistant
from jarvis.memory import MemoryStore
from jarvis.speech import SpeechService


def main():

    # Initialize memory and assistant
    memory = MemoryStore()
    assistant = JarvisAssistant(memory)

    # Initialize speech engine
    speech = SpeechService()

    print("=" * 40)
    print("       JARVIS v0.3")
    print("       Intelligent Voice Assistant")
    print("=" * 40)

    greeting = "Hello! JARVIS is online."

    print(f"Jarvis: {greeting}")
    speech.speak(greeting)

    while True:

        try:
            user_text = input("\nYou: ").strip()

        except (KeyboardInterrupt, EOFError):
            print("\nJarvis: Session ended.")
            break

        if user_text.lower() in {"exit", "quit"}:
            goodbye = "Goodbye!"
            print(f"Jarvis: {goodbye}")
            speech.speak(goodbye)
            break

        # Get assistant response
        response = assistant.respond(user_text)

        # Display response
        print(f"Jarvis: {response}")

        # Speak response
        if response:
            print("[JARVIS SPEECH] Speaking...")
            speech.speak(response)
            print("[JARVIS SPEECH] Finished.")


if __name__ == "__main__":
    main()