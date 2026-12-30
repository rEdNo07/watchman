import os
import json
from google import genai
from google.genai import types

with open("helpers/geminiKey.env", "r") as f:
    os.environ["GeminiKey"] = f.read().strip()

client = genai.Client(api_key = os.getenv("GeminiKey") )

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="You are a sensible, yet slightly sarcastic AI assistant named Heimdall. Keep answers brief, informative, punchy, and suited for spoken conversation."
    ),
)

def askGemini(text):
    try:
        response = chat.send_message(text)
        return response.text
    except Exception as e:
        return f"Error: {e}"
    