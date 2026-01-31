# commands.py
import os
import subprocess
import sys

def execute(action):
    try:
        if action == "open_chrome":
            open_chrome()

        elif action == "open_notepad":
            open_notepad()

        else:
            print("Unknown action:", action)

    except Exception as e:
        print("Action error:", e)


def open_chrome():
    if sys.platform.startswith("win"):
        os.startfile("chrome")
    elif sys.platform.startswith("linux"):
        subprocess.Popen(["google-chrome"])
    elif sys.platform.startswith("darwin"):
        subprocess.Popen(["open", "-a", "Google Chrome"])


def open_notepad():
    if sys.platform.startswith("win"):
        os.startfile("notepad")
    elif sys.platform.startswith("linux"):
        subprocess.Popen(["nano"])
    elif sys.platform.startswith("darwin"):
        subprocess.Popen(["open", "-a", "TextEdit"])
