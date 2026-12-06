
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

def generate_ai_response(prompt):

    if not API_KEY:
        return "API Key not found. Please check your .env file."

    try:
        client = genai.Client(api_key=API_KEY)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                max_output_tokens=400
            )
        )

        return response.text or "No response received."

    except Exception as e:
        return f"AI Error: {str(e)}"
