# THE AI

# Configurations
from dotenv import load_dotenv
load_dotenv()
import os
import openai
from config import MODEL_NAME, TEMPERATURE, MAX_TOKENS, SYSTEM_PROMPT
openai.api_key = os.getenv("OPENAI_API_KEY")

def get_response(user_input):
    # Sending it to model
    response = openai.ChatCompletion.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}
        ],
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS
    )

    # Getting response
    reply = response.choices[0].message.content.strip()

    # Sending it to main.py
    return reply