# brain.py

from config import OPENAI_API_KEY

import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

SYSTEM_PROMPT = """
You are Jarvis.
Return ONLY JSON.
Decide user intent.

Intents:
- chat
- action

Actions allowed:
- open_chrome
- open_notepad

Format:
{
  "intent": "chat | action",
  "reply": "what to say",
  "action": "action_name or null"
}
"""

def think(user_text):
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text}
        ],
        temperature=0.2
    )

    content = response.choices[0].message.content
    return eval(content)  # trusted, structured output
