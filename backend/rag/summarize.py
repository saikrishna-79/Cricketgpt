# backend/rag/summarize.py

import os
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai

# Load .env from backend directory
backend_dir = Path(__file__).parent.parent
env_path = backend_dir / '.env'
load_dotenv(dotenv_path=env_path)

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

MODEL_NAME = "models/gemini-pro"

model = genai.GenerativeModel(MODEL_NAME)


def summarize_with_gemini(context: str, question: str) -> str:
    """
    Summarize Wikipedia content using Gemini 1.5 Flash.
    """
    if not context:
        return ""

    prompt = f"""
You are CricketGPT.

Here is Wikipedia content retrieved for a cricket question.

User Question:
{question}

Wikipedia Extract:
{context}

Task:
- Summarize into a short, accurate cricket answer.
- Keep it factual.
- Do NOT add extra information.

Final Answer:
"""

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"⚠️ Gemini Summary Error: {str(e)}"
