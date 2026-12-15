
from gemini_client import ask_gemini
from file_utils import save_file

history = []

print("Welcome to Gemini Chatbot with Memory!")
print("Type 'help' to see available commands.")
print("Type 'history' to see conversation.")
print("Type 'clear' to clear memory.")
print("Type 'exit' to save and stop.\n")

while True:

    user_message = input("You: ")

    command = user_message.strip().lower()

    if command == "help":

        print("Available commands:")
        print("history - View conversation history")
        print("count - Count total messages")
        print("clear - Clear conversation memory")
        print("exit - Save and exit")

    elif command == "exit":

        conversation_text = ""

        for message in history:
            conversation_text += (
                f'{message["role"]}: {message["text"]}\n'
            )

        save_file("chat_history.txt", conversation_text)

        print("Messages saved:", len(history))
        print("Chatbot: Goodbye!")
        break

    elif command == "history":

        if len(history) == 0:
            print("No conversation history yet.")

        else:
            for message in history:
                print(f'{message["role"]}: {message["text"]}')

    elif command == "count":

        print("Total messages in history:", len(history))

    elif command == "clear":

        history.clear()
        print("Memory cleared")

    else:

        history.append({
            "role": "user",
            "text": user_message
        })

        reply = ask_gemini(history)

        history.append({
            "role": "model",
            "text": reply
        })

        print("Gemini:", reply)

