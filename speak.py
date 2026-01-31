# speak.py
import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 170)   # speed
engine.setProperty("volume", 1.0) # max volume

def speak(text):
    if not text:
        return
    engine.say(text)
    engine.runAndWait()
