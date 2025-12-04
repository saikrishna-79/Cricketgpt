# backend/graph/llm_node.py

import os
import google.generativeai as genai
from pathlib import Path
from dotenv import load_dotenv

# Load .env from backend directory
backend_dir = Path(__file__).parent.parent
env_path = backend_dir / '.env'
load_dotenv(dotenv_path=env_path)

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Choose model
MODEL_NAME = "models/gemini-pro"   # fully supported


def format_with_llm(user_input: str, intent: str, data: dict) -> str:
    """
    Generates final cricket answer with Gemini 1.5 Flash.
    """
    prompt = f"""
You are CricketGPT — a professional cricket assistant.

User Question: {user_input}
Detected Intent: {intent}
Context Data: {data}

Using cricket knowledge + provided data,
give a clean, accurate final answer.
"""

    model = genai.GenerativeModel(MODEL_NAME)

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"⚠️ LLM Error: {str(e)}"
