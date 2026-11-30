import os
import time
import logging

from dotenv import load_dotenv
from google import genai
from google.genai import types

import config

load_dotenv()

# Faltu ke HTTP logs band karo
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("google_genai").setLevel(logging.WARNING)

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(timeout=15000),  # 15 second (milliseconds mein)
)
AI_CONFIG = types.GenerateContentConfig(system_instruction=config.AI_INSTRUCTIONS)

current_model = 0
chat = client.chats.create(model=config.GEMINI_MODELS[0], config=AI_CONFIG)


def switch_to_next_model():
    """Agle backup model par jao, purani baatcheet saath le jao."""
    global chat, current_model
    if current_model + 1 >= len(config.GEMINI_MODELS):
        return False
    current_model += 1
    history = chat.get_history()
    model = config.GEMINI_MODELS[current_model]
    chat = client.chats.create(model=model, config=AI_CONFIG, history=history)
    logging.warning(f"Switched to backup model: {model}")
    return True


def ask_ai(question):
    """AI se jawab laata hai. Fail ho to None."""
    while True:
        # Har model ko 2 baar try karo
        for attempt in range(2):
            try:
                response = chat.send_message(question)
                return response.text.replace("*", "").replace("#", "").strip()
            except Exception as e:
                logging.error(f"AI error (try {attempt + 1}): {e}")
                time.sleep(2)

        # Dono try fail → backup model, ya haar maan lo
        if not switch_to_next_model():
            return None