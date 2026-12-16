# Mitra

A voice assistant for Linux that listens, talks back, remembers facts about you and searches the web.

## Features
- Voice input and a natural female voice (edge-tts)
- Conversation with Gemini
- Long-term memory ("remember that ...")
- Web search for news and current topics
- Opens a fixed list of websites by voice
- Interrupt her by saying "Mitra"

## Setup
```bash
sudo apt install python3-venv python3-dev portaudio19-dev flac mpg123 build-essential
git clone https://github.com/YOUR_USERNAME/mitra-assistant.git
cd mitra-assistant
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then add your Gemini API key
python assistant.py
```

## Example commands
- "remember that my name is Anuj"
- "search latest news about ISRO"
- "open GitHub"