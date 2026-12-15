import os
from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")


client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"



def ask_gemini(history):

    
    conversation = []

    for message in history:
        conversation.append(
            types.Content(
                role=message["role"],
                parts=[types.Part(text=message["text"])]
            )
        )

    response = client.models.generate_content(
        model=MODEL,
        contents=conversation,
        config=types.GenerateContentConfig(
            system_instruction="You are a friendly study buddy who answers in 2-3 simple lines."
        )
    )

    return response.text



history = []

print("Welcome to Gemini Chatbot with Memory!")
print("Type 'history' to see conversation.")
print("Type 'clear' to clear memory.")
print("Type 'exit' to save and stop.\n")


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
