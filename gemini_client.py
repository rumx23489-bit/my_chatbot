
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import SYSTEM_INSTRUCTION


# Load API key from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")


# Create Gemini client
client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"


# Gemini function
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
            system_instruction=SYSTEM_INSTRUCTION
        )
    )

    return response.text
