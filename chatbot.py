import pyttsx3

engine = pyttsx3.init()

import os

print("Chatbot: Hello! I'm your assistant. Type hello to receive a greeting. Type 'shutdown' to turn off the computer.")

while True:
    user_input = input("Enter Command: ")
  
    if "open notepad" in user_input:
        os.system("notepad")
    elif "shutdown" in user_input:
        os.system("shutdown /s /t 1")
    elif user_input in ["bye", "exit"]:
        print("Chatbot: Goodbye!")
        break
    else:
        engine.say("Command not found")
        engine.runAndWait()