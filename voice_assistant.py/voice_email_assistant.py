'''import smtplib
import imaplib
import email
import speech_recognition as sr
import pyttsx3
import time

# ---------- SETUP ----------
engine = pyttsx3.init()
recognizer = sr.Recognizer()

# Speak function
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Listen function
def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            print("You said:", text)
            return text.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn’t understand.")
            return ""
        except sr.RequestError:
            speak("Please check your internet connection.")
            return ""

# ---------- EMAIL SETTINGS ----------
YOUR_EMAIL = "youremail@gmail.com"
YOUR_PASSWORD = "your-app-password"  # Not your Gmail password!

# ---------- SEND EMAIL ----------
def send_email():
    speak("To whom should I send the email?")
    to = input("Enter recipient email: ").strip()
    speak("What should be the subject?")
    subject = input("Subject: ").strip()
    speak("What is the message?")
    body = input("Message: ").strip()

    message = f"Subject: {subject}\n\n{body}"

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(YOUR_EMAIL, YOUR_PASSWORD)
            server.sendmail(YOUR_EMAIL, to, message)
        speak("Email sent successfully.")
    except Exception as e:
        print(e)
        speak("Sorry, I couldn’t send the email.")

# ---------- READ UNREAD EMAILS ----------
def read_unread_emails():
    try:
        mail = imaplib.IMAP4_SSL("imap.gmail.com")
        mail.login(YOUR_EMAIL, YOUR_PASSWORD)
        mail.select("inbox")

        status, messages = mail.search(None, '(UNSEEN)')
        email_ids = messages[0].split()

        if not email_ids:
            speak("You have no unread emails.")
            return

        speak(f"You have {len(email_ids)} unread emails.")

        for i in email_ids[:5]:  # Read first 5 unread emails
            status, data = mail.fetch(i, "(RFC822)")
            msg = email.message_from_bytes(data[0][1])
            subject = msg["subject"]
            from_ = msg["from"]
            speak(f"Email from {from_}. Subject is {subject}.")
            time.sleep(1)
        mail.logout()

    except Exception as e:
        print(e)
        speak("Unable to read your emails right now.")

# ---------- MAIN FUNCTION ----------
def main():
    speak("Hello! I am your voice email assistant. Say send email or read emails.")
    while True:
        command = listen()
        if "send email" in command:
            send_email()
        elif "read email" in command or "read emails" in command:
            read_unread_emails()
        elif "exit" in command or "stop" in command:
            speak("Goodbye!")
            break
        elif command:
            speak("I can send or read emails. Please say a command.")

if __name__ == "__main__":
    main()'''
import speech_recognition as sr
import pyttsx3
import smtplib
import imaplib
import email

# ============ SPEECH FUNCTIONS ============

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        command = r.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except Exception as e:
        print("Sorry, I didn’t catch that. Please repeat.")
        speak("Sorry, I didn’t catch that. Please repeat.")
        return listen()

# ============ EMAIL FUNCTIONS ============

def send_email(to_address, subject, body):
    try:
        # Replace these with your credentials
        sender_email = "mallusucharitha621@gmail.com"
        app_password = "eore swxb hrjh ohsg"  # Use Gmail App Password

        message = f"Subject: {subject}\n\n{body}"

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, app_password)
            server.sendmail(sender_email, to_address, message)

        speak("Email sent successfully.")
        print("✅ Email sent successfully.")
    except Exception as e:
        print("❌ Error sending email:", e)
        speak("Sorry, I could not send the email. Please check your settings.")

def read_unread_emails():
    try:
        email_user = "mallusucharitha621@gmail.com"
        app_password = "eore swxb hrjh ohsg"

        mail = imaplib.IMAP4_SSL("imap.gmail.com")
        mail.login(email_user, app_password)
        mail.select("inbox")

        status, messages = mail.search(None, '(UNSEEN)')
        email_ids = messages[0].split()

        if not email_ids:
            speak("You have no unread emails.")
            print("No unread emails.")
            return

        speak(f"You have {len(email_ids)} unread emails.")
        for e_id in email_ids[:5]:  # Read up to 5 emails
            status, data = mail.fetch(e_id, "(RFC822)")
            raw_email = data[0][1]
            msg = email.message_from_bytes(raw_email)

            sender = msg["From"]
            subject = msg["Subject"]

            speak(f"Email from {sender}. Subject is {subject}. Do you want me to read it?")
            confirm = listen()
            if "yes" in confirm:
                for part in msg.walk():
                    if part.get_content_type() == "text/plain":
                        body = part.get_payload(decode=True).decode()
                        print(f"Message:\n{body}")
                        speak("Reading the message now.")
                        speak(body)
                        break
            else:
                speak("Skipping this email.")

        mail.logout()
    except Exception as e:
        print("❌ Error reading emails:", e)
        speak("Sorry, I couldn't read your emails. Please check your settings.")

# ============ HELPER FOR VOICE EMAIL ADDRESS ============

def get_email_address():
    speak("Please spell out the recipient's email address. Say it letter by letter. For example, s u c h a r i t h a at gmail dot com.")
    
    email_spoken = listen().lower()
    # Fix common mistakes
    replacements = {
        " at ": "@",
        " dot ": ".",
        " gmail calm": "gmail.com",
        " gmail com": "gmail.com",
        " yahoo calm": "yahoo.com",
        " outlook calm": "outlook.com",
        " ": ""  # remove spaces
    }
    for old, new in replacements.items():
        email_spoken = email_spoken.replace(old, new)

    email_spoken = email_spoken.replace("underscore", "_").replace(" dash ", "-")

    speak(f"You said {email_spoken}. Is that correct?")
    confirm = listen()
    if "yes" in confirm or "correct" in confirm:
        return email_spoken
    else:
        speak("Let's try again.")
        return get_email_address()

# ============ MAIN ASSISTANT LOOP ============

def main():
    speak("Hello! I am your voice email assistant.")
    speak("You can say 'send email', 'read email', or 'stop' to exit.")

    while True:
        command = listen()

        if "send" in command:
            speak("Okay. Let's send an email.")
            to_address = get_email_address()

            speak("What is the subject?")
            subject = listen()
            speak(f"You said subject: {subject}. Is that correct?")
            confirm_subject = listen()
            if "no" in confirm_subject:
                speak("Please say the subject again.")
                subject = listen()

            speak("What should I say in the email?")
            body = listen()
            speak(f"You said message: {body}. Is that correct?")
            confirm_body = listen()
            if "no" in confirm_body:
                speak("Please say the message again.")
                body = listen()

            speak(f"Confirming. Send email to {to_address}, subject {subject}, and message {body}. Should I send it?")
            confirmation = listen()
            if "yes" in confirmation or "send" in confirmation:
                send_email(to_address, subject, body)
            else:
                speak("Okay, cancelling the email.")

        elif "read" in command:
            speak("Checking your unread emails. Please wait...")
            read_unread_emails()

        elif "stop" in command or "exit" in command or "quit" in command:
            speak("Okay, stopping now. Goodbye!")
            break

        else:
            speak("Sorry, I didn't get that. Please say send email, read email, or stop.")

# ============ RUN THE PROGRAM ============

if __name__ == "__main__":
    main()
