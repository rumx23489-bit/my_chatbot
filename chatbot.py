# Question 1: Echo Bot (Without Gemni)
# Write a program using a while loop that keeps asking the user for a message and replies with
# the same message in uppercase.
# 1. The loop should keep running until the user types &quot;exit&quot; or &quot;bye&quot;, in any form (&quot;EXIT&quot;, &quot;
# Bye &quot;), and then stop using break.
# 2. If the user presses Enter without typing anything, print &quot;Please type something&quot; and ask
# again.
# 3. When the loop stops, print how many messages the user sent (don&#39;t count the exit
# message or empty messages).

# message_count = 0  

# while True:
#     user_input = input("You: ")
    
    
#     cleaned_input = user_input.strip()
    
    
#     if cleaned_input.lower() in ["exit", "bye"]:
#         print("Bot: Goodbye!")
#         break
        
    
#     if cleaned_input == "":
#         print("Bot: Please type something")
#         continue
        
    
#     message_count += 1
#     print(f"Bot: {cleaned_input.upper()}")

# print(f"You sent {message_count} messages.")




# Question 2: Simple Gemini Chatbot (bina memory ke)
# 1. Using your ask_gemini() function, make a chatbot that keeps chatting with the user in
# a while loop.
# 2. Each user message is sent to Gemini and the reply is printed.
# 3. Typing &quot;exit&quot; (in any form) stops the chatbot using break.
# 4. Give the chatbot a personality using a system instruction (for example: &quot;You are a
# friendly study buddy who answers in 2-3 lines&quot;).
# 5. Test it: First tell the bot &quot;My name is Ali&quot;, then ask &quot;What is my name?&quot; Note down
# what happens.
# ans: it doesn't remember the name when asked even if told becuase contents=prompt not given here anything.
# 6. Answer in your own words: why doesn&#39;t the bot remember your name?
# ans: because there is no contents and it has not memeory as well
# (if bhut saare quetsion answers ki dictionary bn gyi hai let say 5000 aur wo context window se bahar hogya hai tu how will me ory works and accept whole hsitory)

# import os
# from dotenv import load_dotenv   
# from google import genai
# from google.genai import types


# load_dotenv()

# API_KEY = os.getenv("GEMINI_API_KEY")


# if not API_KEY:
#     raise ValueError("GEMINI_API_KEY not found. Check your .env file.")


# client = genai.Client(api_key=API_KEY)

# MODEL = "gemini-3.5-flash-lite"



# def ask_gemini(prompt):

#     response = client.models.generate_content(
#         model=MODEL,
#         contents=prompt,
#         config=types.GenerateContentConfig(
#             system_instruction="You are a friendly study buddy who answers in 2-3 simple lines."
#         )
#     )

#     return response.text



# print("Welcome to Simple Gemini Chatbot!")
# print("Type 'exit' to stop the chatbot.\n")

# while True:

#     user_message = input("You: ")

    
#     if user_message.strip().lower() == "exit":
#         print("Chatbot: Goodbye! Have a nice day.")
#         break

   
#     reply = ask_gemini(user_message)

    
#     print("Gemini:", reply)


# Question 3: Chatbot with memory
# 1. Improve your Question 2 chatbot so it remembers the conversation. Create an empty list
# history, and after every message add a dictionary to it:

# a. the user&#39;s message as {&quot;role&quot;: &quot;user&quot;, &quot;text&quot;: &quot;...&quot;}
# b. Gemini&#39;s reply as {&quot;role&quot;: &quot;model&quot;, &quot;text&quot;: &quot;...&quot;}
# 2. Every time, send the whole history to Gemini, not just the latest message.
# 3. Add these commands:
# a. history → prints the full conversation so far, like user: hello and model:
# Hi there!
# b. clear → empties the history and prints &quot;Memory cleared&quot;
# c. exit → saves the full conversation into chat_history.txt, prints how many
# messages were saved using len(), and stops

# 4. Test it: Tell the bot your name, ask &quot;What is my name?&quot; (it should remember now), then
# type clear and ask again (it should forget).


# import os
# from dotenv import load_dotenv
# from google import genai
# from google.genai import types


# load_dotenv()

# API_KEY = os.getenv("GEMINI_API_KEY")

# if not API_KEY:
#     raise ValueError("GEMINI_API_KEY not found. Check your .env file.")


# client = genai.Client(api_key=API_KEY)

# MODEL = "gemini-3.5-flash-lite"



# def ask_gemini(history):

    
#     conversation = []

#     for message in history:
#         conversation.append(
#             types.Content(
#                 role=message["role"],
#                 parts=[types.Part(text=message["text"])]
#             )
#         )

#     response = client.models.generate_content(
#         model=MODEL,
#         contents=conversation,
#         config=types.GenerateContentConfig(
#             system_instruction="You are a friendly study buddy who answers in 2-3 simple lines."
#         )
#     )

#     return response.text



# history = []

# print("Welcome to Gemini Chatbot with Memory!")
# print("Type 'history' to see conversation.")
# print("Type 'clear' to clear memory.")
# print("Type 'exit' to save and stop.\n")


# while True:

#     user_message = input("You: ")

#     command = user_message.strip().lower()

    
#     if command == "exit":

#         with open("chat_history.txt", "w", encoding="utf-8") as file:

#             for message in history:
#                 file.write(f'{message["role"]}: {message["text"]}\n')

#         print("Messages saved:", len(history))
#         print("Chatbot: Goodbye!")
#         break

    
#     elif command == "history":

#         if len(history) == 0:
#             print("No conversation history yet.")

#         else:
#             for message in history:
#                 print(f'{message["role"]}: {message["text"]}')

    
#     elif command == "clear":

#         history.clear()
#         print("Memory cleared")

    
#     else:

        
#         history.append({
#             "role": "user",
#             "text": user_message
#         })

        
#         reply = ask_gemini(history)

        
#         history.append({
#             "role": "model",
#             "text": reply
#         })

#         print("Gemini:", reply)
