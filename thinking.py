# THE AI

# Configurations
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI
from config import MODEL_NAME, SYSTEM_PROMPT
# Client automatically reads OPENAI_API_KEY from environment
client = OpenAI()

def get_response(user_input):
    # Sending it to model
    response = client.responses.create(
        model=MODEL_NAME,
        instructions=SYSTEM_PROMPT,
        input=user_input,
    )

    # Getting response
    reply = response.output_text

    # Sending it back to main.py
    return reply