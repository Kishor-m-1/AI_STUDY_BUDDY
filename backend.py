import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

def get_ai_response(mode, user_input):
    """
    Generate AI response based on user mode and input.
    """
    if not user_input.strip():
        return "⚠️ Please provide some input."

    if mode == "Explain Topic":
        prompt = f"Explain this topic in simple terms: {user_input}"
    elif mode == "Summarize Notes":
        prompt = f"Summarize these study notes clearly and concisely: {user_input}"
    elif mode == "Generate Quiz":
        prompt = f"Create 5 quiz questions (with answers) from this topic: {user_input}"
    elif mode == "Create Flashcards":
        prompt = f"Create study flashcards (Q&A format) for: {user_input}"
    else:
        prompt = user_input

    response = model.generate_content(prompt)
    return response.text
