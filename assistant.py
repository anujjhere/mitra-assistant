import datetime
import json
import subprocess
import webbrowser

import speech_recognition as sr
from ddgs import DDGS
from dotenv import load_dotenv
from google import genai
import urllib.parse

load_dotenv()
client = genai.Client()
last_id = None

MODEL = "gemini-3.5-flash-lite"
MEMORY_FILE = "memory.json"


SITES = {
    "youtube": "https://www.youtube.com",
    "github": "https://github.com",
    "gmail": "https://mail.google.com",
    "google": "https://www.google.com",
    "chatgpt": "https://chatgpt.com",
    "stack overflow": "https://stackoverflow.com",
}


def open_site(command):
    for name, url in SITES.items():
        if name in command:
            speak("Opening " + name)
            webbrowser.open(url)
            return True
    return False


def google_search(command):
    query = command.split("google ", 1)[1]
    speak("Searching Google for " + query)
    webbrowser.open("https://www.google.com/search?q=" + urllib.parse.quote(query))

def load_memory():
    try:
        with open(MEMORY_FILE) as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_memory():
    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=2)


memory = load_memory()

recognizer = sr.Recognizer()
recognizer.pause_threshold = 1.0

with sr.Microphone() as source:
    print("Stay quiet, checking background noise...")
    recognizer.adjust_for_ambient_noise(source, duration=1)

recognizer.dynamic_energy_threshold = False
#recognizer.energy_threshold *= 1.5
print("Threshold:", recognizer.energy_threshold)

def speak(text):
    print("Mitra:", text)
    subprocess.run(["edge-tts", "--voice", "en-IN-NeerjaNeural",
                    "--text", text, "--write-media", "reply.mp3"])
    subprocess.run(["mpg123", "-q", "reply.mp3"])


def listen():
    with sr.Microphone() as source:
        print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=8, phrase_time_limit=20)
        except sr.WaitTimeoutError:
            return ""

    print("Recognising...")
    try:
        text = recognizer.recognize_google(audio, language="en-IN")
        print("You:", text)
        return text.lower()
    except (sr.UnknownValueError, sr.RequestError):
        return ""


def search_web(query):
    print("Searching...")
    try:
        results = DDGS(timeout=10).text(query, region="in-en", max_results=5)
        return "\n".join(r["title"] + ": " + r["body"] for r in results)
    except Exception as error:
        print("Search error:", error)
        return "Search failed."


def think(question):
    global last_id
    prompt = question
    if "search" in question or "latest" in question or "news" in question:
        prompt = question + "\n\nWeb results:\n" + search_web(question)

    print("Thinking...")
    facts = "; ".join(memory) or "nothing yet"
    today = datetime.date.today().strftime("%d %B %Y")
    instruction = (
        "You are Mitra, a smart and friendly voice assistant. "
        "Keep answers short and direct. If the user asks you to explain "
        "or go into detail, explain clearly with an example. "
        "If web results are given, answer from them. If the search failed "
        "or you are not sure, say so. Do not use symbols or lists. "
        f"Today is {today}. Facts about the user: {facts}"
    )
    try:
        reply = client.interactions.create(
            model=MODEL,
            input=prompt,
            system_instruction=instruction,
            previous_interaction_id=last_id,
        )
        last_id = reply.id
        return reply.output_text
    except Exception as error:
        print("Error:", error)
        return "Sorry, I could not reach my brain."


speak("Hello, I am Mitra. How can I help?")

while True:
    command = listen()

    if command == "":
        continue
    elif command.startswith("remember that "):
        memory.append(command.removeprefix("remember that "))
        save_memory()
        speak("Okay, I will remember that.")
    elif "forget everything" in command:
        memory.clear()
        save_memory()
        last_id = None
        speak("I have cleared my memory.")
    elif command.startswith("open ") and open_site(command):
        pass
    elif command.startswith("google "):
        google_search(command)
        speak("The time is " + datetime.datetime.now().strftime("%I:%M %p"))
    elif "bye" in command:
        speak("Goodbye!")
        break
    else:
        speak(think(command))