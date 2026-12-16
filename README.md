# 🎙️ Mitra: A Voice AI Assistant

Mitra ("friend" in Hindi) is a voice-controlled assistant for Linux. You talk to her, she answers out loud in a natural voice, remembers facts about you, searches the internet for current information and opens websites by voice.

I built it as a first-year CS student to learn how speech recognition, APIs, AI models and memory fit together.

## 🎬 Demo

[Watch the demo](YOUR_VIDEO_LINK)

![Mitra running in the terminal](screenshot.png)

##  Features

- **Voice input:** speak naturally, tuned for Indian English (`en-IN`)
- **Natural voice output:** female neural voice using `edge-tts`
- **Conversation:** uses Google Gemini and remembers what was said earlier in the session
- **Long-term memory:** say "remember that ..." and the fact is saved in `memory.json`, then used in future conversations
- **Internet search:** current news and topics come from a web search that the model summarises
- **Voice shortcuts:** "open GitHub", "google python decorators", "what time is it"
- **Interrupt her:** say "Mitra" while she's speaking and she stops and listens
- **Safe by design:** she can only open websites from a fixed list

##  How it works

```
Microphone → SpeechRecognition → Python logic → Gemini (+ web search + memory)
                                       │
                                       ├── commands: open sites, time, remember, forget
                                       ▼
                       edge-tts → MP3 → speakers
```

1. **Listen:** `SpeechRecognition` records until you pause and sends the audio to Google's speech service for text.
2. **Decide:** simple rules handle commands such as "open GitHub". Everything else goes to the AI.
3. **Think:** the question, your saved facts and today's date are sent to Gemini through the `google-genai` library. If you say "search", "latest" or "news", web results from `ddgs` are added.
4. **Speak:** `edge-tts` turns the reply into speech and `mpg123` plays it.
5. **Remember:** facts you ask her to remember are stored in `memory.json` and sent with every question. The AI model itself doesn't learn anything.

##  Tech stack

| Part | Tool |
|---|---|
| Language | Python 3 |
| Speech to text | SpeechRecognition (Google Web Speech) |
| AI model | Google Gemini via `google-genai` |
| Text to speech | edge-tts |
| Audio playback | mpg123 |
| Web search | ddgs (DuckDuckGo and others) |
| Secrets | python-dotenv |

##  Requirements

- Linux (developed on a Debian/Ubuntu-based system)
- Python 3.10 or newer
- A working microphone (earphones with a mic are recommended)
- Internet connection
- A free Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)

##  Setup

```bash
# 1. System packages
sudo apt install python3-venv python3-dev portaudio19-dev flac mpg123 build-essential

# 2. Get the code
git clone https://github.com/YOUR_USERNAME/mitra-assistant.git
cd mitra-assistant

# 3. Virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 4. Python libraries
pip install -r requirements.txt

# 5. Add your API key
cp .env.example .env
# open .env and replace your_key_here with your real key

# 6. Run
python assistant.py
```

When you see `Stay quiet, checking background noise...`, stay silent for a second. Speak when it says `Listening...`.

##  Example commands

| Say | What happens |
|---|---|
| "Remember that my name is Anuj" | Saves the fact to memory |
| "What is my name?" | Answers from memory |
| "Search latest news about ISRO" | Searches the web and summarises |
| "Explain functions in Python" | Explains with an example |
| "Open GitHub" | Opens the site in your browser |
| "Google python decorators" | Opens a Google search |
| "What time is it?" | Tells the time |
| "Forget everything" | Clears memory |
| "Bye" | Exits |

##  Project structure

```
mitra-assistant/
├── assistant.py        # main program
├── requirements.txt    # Python dependencies
├── .env.example        # template for your API key
├── .gitignore          # keeps secrets out of Git
└── README.md
```

Created when you run it (and ignored by Git): `.env`, `memory.json`, `reply.mp3`.

##  Privacy and safety

- Your API key stays in `.env`, which is never uploaded.
- Your saved facts stay on your computer in `memory.json`, but they **are sent to Gemini** with each question.
- Speech recognition sends your audio to Google.
- On the free Gemini tier, Google may use your requests to improve its products, so don't say anything private.
- Mitra only opens websites from a fixed `SITES` list. She never runs commands from speech or from AI replies.
- Web results are treated as information only.
|

##  Known limitations

- Requires internet for speech recognition, the AI and the voice
- Keyword-based triggers for search and commands, so wording matters
- Interrupting by saying "Mitra" has a short delay and works best with earphones
- Free API tiers have daily limits
- Tested on Linux only

##  Roadmap

- [ ] Wake word ("Mitra") instead of always listening
- [ ] Let the AI choose its own tools
- [ ] Offline speech recognition
- [ ] More voice commands (reminders, notes)
- [ ] Better memory: automatically save important facts
- [ ] Simple graphical interface


## 👤 Author

**Anuj Vishwakarma**
GitHub: [@anujjhere](https://github.com/anujjhere)
