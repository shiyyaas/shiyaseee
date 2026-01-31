# main.py
from listen import listen
from brain import think
from speak import speak
from commands import execute

WAKE_WORD = "shiyaseee"

def main():
    speak("Jarvis online.")

    while True:
        text = listen()
        if not text:
            continue

        text = text.lower()

        # wake word check
        if WAKE_WORD not in text:
            continue

        # remove wake word
        command_text = text.replace(WAKE_WORD, "").strip()
        if not command_text:
            continue

        # brain decides
        decision = think(command_text)
        """
        decision = {
            "intent": "chat" | "action",
            "reply": "text to speak",
            "action": "open_chrome" (optional)
        }
        """

        if decision["intent"] == "chat":
            speak(decision["reply"])

        elif decision["intent"] == "action":
            speak(decision["reply"])
            execute(decision["action"])

if __name__ == "__main__":
    main()
