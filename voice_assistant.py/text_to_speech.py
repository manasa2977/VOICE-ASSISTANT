import pyttsx3

# Initialize text-to-speech engine
engine = pyttsx3.init()

while True:
    text = input("Enter text to speak (or type 'exit' to quit): ")

    if text.lower() == "exit":
        print("Goodbye!")
        engine.say("Goodbye!")
        engine.runAndWait()
        break

    # Speak the entered text
    engine.say(text)
    engine.runAndWait()

