# In file: smartos/__main__.py
from smartos.core.nlu import parse_command
from smartos.core.task_mapper import map_task
from smartos.api.voice_handler import listen_for_command, speak

def run_voice_mode():
    """Runs the assistant in a continuous voice loop."""
    speak("Voice Mode activated. How can I help you?")
    
    while True:
        command = listen_for_command()
        
        if command:
            if "exit" in command.lower() or "goodbye" in command.lower():
                speak("Exiting Voice Mode.")
                break
            
            parsed_command = parse_command(command)
            result = map_task(parsed_command)
            speak(result)

def run_chat_mode():
    """Runs the assistant in a text-based chat loop."""
    print("Chat Mode activated. Type 'exit' to quit.")
    
    while True:
        command = input("You: ")
        if command.lower() == 'exit':
            print("Exiting Chat Mode.")
            break
            
        parsed_command = parse_command(command)
        result = map_task(parsed_command)
        print(f"SmartOS: {result}")

def main():
    """Main entry point with mode selection."""
    print("--- Welcome to SmartOS Assistant ---")
    while True:
        print("\nPlease select a mode:")
        print("1: Voice Mode")
        print("2: Chat Mode")
        print("Type 'exit' to close the assistant.")
        
        choice = input("Enter your choice (1 or 2): ")
        
        if choice == '1':
            run_voice_mode()
        elif choice == '2':
            run_chat_mode()
        elif choice.lower() == 'exit':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()