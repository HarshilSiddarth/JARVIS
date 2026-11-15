from jarvis.assistant import JarvisAssistant

def main():

    assistant = JarvisAssistant()

    print("=" * 40)
    print("       JARVIS v0.1")
    print("       Local Assistant")
    print("=" * 40)

    print("Type 'help' to see available commands.")

    while True:

        try:
            user_text = input("\nYou: ").strip()

        except (EOFError, KeyboardInterrupt):
            print("\nJarvis: Session ended.")
            break

        if user_text.lower() in {"exit", "quit"}:
            print("Jarvis: Goodbye.")
            break

        response = assistant.respond(user_text)

        print(f"Jarvis: {response}")

if __name__ == "__main__":
    main()