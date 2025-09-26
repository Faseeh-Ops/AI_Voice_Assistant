import speech_recognition as sr
import pyttsx3
import json
import os


# Load roadmap data from JSON file
def load_roadmap():
    try:
        with open('quest_and_ans.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print("❌ Error: quest_and_ans.json not found!")
        return {}


# Global roadmap data
roadmap_data = load_roadmap()

recognizer = sr.Recognizer()


def speak(text):
    print(f"🤖 Assistant: {text}")
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 175)
        engine.setProperty('volume', 1.0)
        voices = engine.getProperty('voices')

        # Try to use a suitable voice
        if voices:
            engine.setProperty('voice', voices[0].id)

        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"[Speech Error] {e}")
        print("⚠️  Text-to-speech failed, but continuing with text output...")


def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("🎤 Listening... (say 'exit' to quit)")
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
            command = recognizer.recognize_google(audio)
            print(f"🗣 You said: {command}")
            return command.lower()
        except sr.WaitTimeoutError:
            print("⏳ Listening timed out, try again.")
            return ""
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            speak("Speech recognition service is unavailable.")
            return ""


def get_topic_response(query):
    """Search for topic in roadmap data"""
    query = query.lower()

    # Search through all levels
    for level in roadmap_data:
        for topic in roadmap_data[level]:
            if any(word in topic.lower() for word in query.split()):
                return roadmap_data[level][topic]

    # Check for specific keywords
    keyword_map = {
        "python": "Learn Python syntax, variables, loops, functions, data structures, file handling, and object-oriented programming.",
        "data structure": "Lists, tuples, dictionaries, sets, stacks, queues, linked lists, trees, graphs, and algorithms.",
        "linear algebra": "Vectors, matrices, operations, eigenvalues, eigenvectors, and matrix factorization.",
        "calculus": "Derivatives, integrals, gradients, chain rule, and optimization.",
        "probability": "Basic probability, conditional probability, Bayes theorem, distributions.",
        "statistics": "Descriptive statistics, inferential statistics, hypothesis testing, and confidence intervals.",
        "roadmap": "The AI and ML roadmap starts with Python basics, statistics, and linear algebra. Then learn data preprocessing, supervised and unsupervised learning, deep learning, natural language processing, and finally deployment."
    }

    for keyword, response in keyword_map.items():
        if keyword in query:
            return response

    return None


def main():
    speak("Hello Faizan! I am your AI and ML roadmap assistant. Ask me about any topic.")
    speak("Available levels: Beginner, Intermediate, Advanced. What would you like to learn?")

    while True:
        query = listen()
        if not query:
            continue

        if "exit" in query or "quit" in query or "stop" in query:
            speak("Goodbye! Happy learning!")
            break

        # Get response from roadmap
        response = get_topic_response(query)

        if response:
            speak(response)
        else:
            speak(
                "I can help you with topics like machine learning, deep learning, Python basics, statistics, and more. Try asking about specific topics or say 'roadmap' for guidance.")



if __name__ == "__main__":
    main()