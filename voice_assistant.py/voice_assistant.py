import pyttsx3
import speech_recognition as sr

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Function to speak text
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Initialize speech recognizer
recognizer = sr.Recognizer()

# Listen to microphone and return text
def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            print("You said:", text)
            return text.lower()
        except sr.UnknownValueError:
            print("Sorry, I could not understand.")
            return ""
        except sr.RequestError:
            print("Could not request results; check internet connection.")
            return ""

# Main program
speak("Hello! I am your voice assistant.")
while True:
    command = listen()
    if "hello" in command:
        speak("Hello! How are you?")
    elif "stop" in command or "exit" in command:
        speak("Goodbye!")
        break
    elif command != "":
        speak(f"You said: {command}")
