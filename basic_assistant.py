import speech_recognition as sr
import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = recognizer.listen(source)
    try:
        query = recognizer.recognize_google(audio)
        print(f"You said: {query}")
        return query
    except sr.UnknownValueError:
        print("⚠️ Didn't catch that.")
        return ""
    except sr.RequestError:
        print("⚠️ Speech service error.")
        return ""

def main():
    speak("Hello! I'm your basic assistant.")
    while True:
        query = listen().lower()
        if "exit" in query or "stop" in query:
            speak("Goodbye!")
            break
        elif "hello" in query:
            speak("Hello there! How can I help?")
        elif query:
            speak("You said " + query)

if __name__ == "__main__":
    main()
