import speech_recognition as sr
import pyttsx3
from huggingface_hub import InferenceClient

# 🧠 Initialize the Hugging Face model client
# Make sure you have logged in with: huggingface-cli login
client = InferenceClient("mistralai/Mistral-7B-Instruct-v0.2")

# 🎙️ Text-to-Speech setup
def speak(text):
    """Convert text to speech."""
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

# 🎧 Speech-to-Text setup
def listen():
    """Listen to user's voice and return recognized text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print(f"🗣️ You said: {text}")
        return text
    except sr.UnknownValueError:
        print("❌ Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        print("⚠️ Speech recognition service unavailable.")
        return ""

# 💬 Mistral conversational AI
def ai_response(user_prompt):
    """Send the user's prompt to Mistral model and return AI response."""
    try:
        conversation = [{"role": "user", "content": user_prompt}]
        response = client.conversational(conversation)
        return response.generated_text.strip()
    except Exception as e:
        print("⚠️ AI Error:", e)
        return "Sorry, there was an issue communicating with the AI."

# 🚀 Main assistant loop
def main():
    speak("Hello! I'm your Mistral voice assistant. How can I help you today?")
    while True:
        query = listen().lower()
        if "exit" in query or "stop" in query or "quit" in query:
            speak("Goodbye! Have a great day.")
            break
        elif query:
            reply = ai_response(query)
            print("🤖 Assistant:", reply)
            speak(reply)

if __name__ == "__main__":
    main()
