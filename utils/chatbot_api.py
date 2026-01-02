# utils/chatbot_api.py
# __define-ocg__  Google Gemini 2.5 Flash Fitness Chatbot (working build)
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

# ✅ use an available model from your list
model = genai.GenerativeModel("models/gemini-2.5-flash")

def ask_fitness_bot(question):
    try:
        if not GEMINI_API_KEY:
            return "Error: Gemini API key not found. Please add it to your .env file."

        prompt = (
            "You are a friendly and knowledgeable AI fitness and nutrition coach. "
            "Give short, motivating, and science-based answers.\n\n"
            f"Question: {question}"
        )

        response = model.generate_content(prompt)
        return response.text.strip() if response and response.text else "Sorry, I couldn’t generate a response."
    except Exception as e:
        return f"Error: {type(e).__name__} - {e}"
