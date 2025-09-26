import speech_recognition as sr
import pyttsx3
import json


# Load roadmap data
def load_roadmap():
    try:
        with open('quest_and_ans.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print("❌ Error: quest_and_ans.json not found!")
        return {}


ai_ml_roadmap = load_roadmap()


def speak(text):
    print(f"🤖 Assistant: {text}")
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 175)
        engine.setProperty('volume', 1.0)
        voices = engine.getProperty('voices')
        if voices:
            engine.setProperty('voice', voices[0].id)
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"[Speech Error] {e}")


def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening... (say 'exit' to quit)")
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=8)
            query = r.recognize_google(audio)
            print(f"🗣 You said: {query}")
            return query.lower()
        except sr.WaitTimeoutError:
            print("⏳ Timeout - no speech detected")
            return ""
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            speak("Speech recognition service is unavailable.")
            return ""


def search_roadmap(query):
    """Search for topic in roadmap data"""
    query = query.lower()

    for level in ai_ml_roadmap:
        for topic in ai_ml_roadmap[level]:
            if any(word in topic.lower() for word in query.split()):
                return ai_ml_roadmap[level][topic]

    return None


def main():
    speak("Hello! I am your AI and ML roadmap assistant. Ask me about any topic.")

    while True:
        query = listen()
        if not query:
            continue

        if query in ["exit", "quit", "stop"]:
            speak("Goodbye! Happy learning!")
            break

        response = search_roadmap(query)

        if response:
            speak(response)
        else:
            speak(
                "I can help you with AI/ML topics. Try asking about machine learning, deep learning, or specific algorithms.")


if __name__ == "__main__":
    main()