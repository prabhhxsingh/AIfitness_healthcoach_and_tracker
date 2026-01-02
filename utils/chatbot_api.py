# utils/chatbot_api.py
# 🚀 CampusMate AI Chatbot — Gemini 2.5 Flash + Memory (Answers All Topics)

import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load API key from .env
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("models/gemini-2.5-flash")

# 🧠 Memory buffer (stores last 3–4 interactions)
chat_memory = []


def ask_fitness_bot(user_input):
    """
    CampusMate – now a multi-topic intelligent chatbot.
    It keeps short-term memory (last few messages) and replies helpfully to *any* question:
    fitness, coding, history, AI, general knowledge, etc.
    """

    global chat_memory

    try:
        if not GEMINI_API_KEY:
            return "⚠️ Error: Gemini API key not found. Please add it to your .env file."

        # Append current message to memory
        chat_memory.append({"role": "user", "content": user_input})

        # Keep only last 6 messages for context
        if len(chat_memory) > 6:
            chat_memory = chat_memory[-6:]

        # Build contextual conversation
        context = "\n".join(
            [f"{msg['role'].capitalize()}: {msg['content']}" for msg in chat_memory]
        )

        # 💬 Flexible prompt — can answer any topic
        prompt = (
            "You are 'Ai Coach' — an intelligent, friendly, and conversational AI assistant. "
            "You can answer *any* type of question — academic, fitness, lifestyle, coding, science, general knowledge, etc. "
            "Maintain a natural, encouraging, and human-like tone while replying briefly but meaningfully.\n\n"
            "Here’s the conversation so far:\n"
            f"{context}\n\n"
            f"User: {user_input}\n"
            "CampusMate:"
        )

        # Generate response from Gemini
        response = model.generate_content(prompt)
        bot_reply = (
            response.text.strip()
            if response and response.text
            else "Hmm, I didn’t quite catch that. Could you rephrase?"
        )

        # Save bot reply to memory
        chat_memory.append({"role": "Ai Coach", "content": bot_reply})

        return bot_reply

    except Exception as e:
        return f"⚠️ Error: {type(e).__name__} - {e}"
