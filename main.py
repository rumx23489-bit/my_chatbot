while True:

    user_message = input("You: ")

    command = user_message.strip().lower()

    
    if command == "exit":

        with open("chat_history.txt", "w", encoding="utf-8") as file:

            for message in history:
                file.write(f'{message["role"]}: {message["text"]}\n')

        print("Messages saved:", len(history))
        print("Chatbot: Goodbye!")
        break

    
    elif command == "history":

        if len(history) == 0:
            print("No conversation history yet.")

        else:
            for message in history:
                print(f'{message["role"]}: {message["text"]}')

    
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
