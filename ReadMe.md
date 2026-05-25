# J.A.R.V.I.S — Personal Voice Assistant

A Python-based personal voice assistant inspired by the AI system from Iron Man. Built as an independent project after completing my Python course, combining self-learned skills with independent research, tutorial references and AI-assisted concept understanding.

---

## About This Project

After finishing my Python course, I wanted to build something real — not just a tutorial clone, but a project I could actually use and be proud of. J.A.R.V.I.S is that project.

I designed the entire feature set myself, wrote and structured the code myself, and debugged every single error independently. Throughout the process I used tutorials as learning references and AI tools for concept clarification — but every line of code was written, understood, and fixed by me. This project pushed me through real-world problems like deprecated packages, regional API restrictions, quota limits, and version conflicts — and solved all of them.
At first I was thinking to design the system to open sites in browser and playing music only then I thought to make it interactive with user so I added AI with that. User can naturally communicate and ask anything to JARVIS. 

---

## Features

- Wake word detection — say "Jarvis", "Hey Jarvis", or "Ok Jarvis" to activate
- Voice response with text-to-speech output via pyttsx3
- Speech recognition using Google Speech Recognition API
- AI-powered conversation using Groq API with Llama 3.1
- Open websites by voice — YouTube, GitHub, Facebook, LinkedIn, ChatGPT, Claude, Gemini, Grok, WhatsApp, and more
- Play music from a personal library via YouTube
- Tell jokes using the pyjokes library
- Natural small talk — greetings, status replies, and self-introduction
- Secure API key management using environment variables and a .env file

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.10+ | Core language |
| SpeechRecognition | Microphone input and speech-to-text |
| pyttsx3 | Text-to-speech output |
| Groq API (Llama 3.1) | AI conversation engine |
| pyjokes | Joke generation |
| python-dotenv | Secure API key management |
| PyAudio | Audio stream handling |
| webbrowser | Opening URLs from voice commands |

---

## Project Structure

```
jarvis/
├── main.py            # Core assistant logic
├── musiclibrary.py    # Personal music playlist with YouTube links
├── requirements.txt   # Python dependencies
├── .env               # API keys (never pushed to GitHub)
├── .gitignore         # Excludes sensitive files from version control
└── README.md
```

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/RI-Rimon/jarvis.git
cd jarvis
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If PyAudio fails on Windows:

```bash
pip install pipwin
pipwin install pyaudio
```

### 4. Get a free Groq API key

Go to https://console.groq.com, sign up with your Google account, navigate to API Keys, and create a new key. It is completely free with no credit card required.

### 5. Create a .env file

Create a file named `.env` in the project root and add:

```
GROQ_API_KEY=your_groq_api_key_here
```

### 6. Run Jarvis

```bash
python main.py
```

---

## Voice Commands

| You Say | Jarvis Does |
|---|---|
| Jarvis / Hey Jarvis | Wakes up and responds "Yes Sir" |
| Open YouTube | Opens YouTube in the browser |
| Open GitHub | Opens GitHub in the browser |
| Open ChatGPT | Opens ChatGPT in the browser |
| Open Claude | Opens Claude in the browser |
| Play Aadat | Plays the song from your music library |
| Jarvis say me a joke | Tells a joke |
| How are you? | Starts a small talk conversation |
| What are you doing? | Replies "Waiting for your command, sir" |
| Who are you? | Introduces itself |
| Tell me about Bangladesh | Answered by AI |
| Any question | Answered by AI |
| Any natural Communication| Answered by AI |
| Goodbye / Exit / Bye | Shuts down Jarvis |

---

## Music Library

The `musiclibrary.py` file contains a personal playlist with direct YouTube links. Currently includes Aadat, Aaoge Tum Kabhi, Choo Loo, Love Me Not, Tere Bin, Back to Friends, End of Beginning, Perfect and etc. 

To add a new song, open `musiclibrary.py` and add a new line:

```python
"song name in lowercase": "https://youtube.com/watch?v=XXXX",
```

---

## Security

The `.env` file is listed in `.gitignore` and will never be pushed to GitHub. Never share your API key publicly or hardcode it directly into your source files.

---

## What I Learned Building This

- Working with real microphone input and audio streams in Python
- Integrating speech recognition and text-to-speech engines
- Connecting to and consuming external REST APIs
- Managing secrets securely using environment variables
- Reading and understanding real error messages — deprecated packages, quota limits, decommissioned models, regional API restrictions
- Structuring a multi-file Python project cleanly
- Using virtual environments properly in a real development workflow

---

## Challenges I Faced and Solved

- `google.generativeai` package was deprecated mid-development — migrated to `google-genai`
- Gemini free tier is not available in Bangladesh — switched to Groq API as an alternative
- Groq model `llama3-8b-8192` was decommissioned — updated to `llama-3.1-8b-instant`
- `pipwin` was incompatible with Python 3.13 — used direct PyAudio installation instead
- Speech recognition delay — tuned energy threshold, pause threshold, and ambient noise duration for faster response

---

## Acknowledgements

- Groq for providing a fast and free AI inference API
- Google Speech Recognition for voice input processing
- pyttsx3 and pyjokes open source libraries
- Tutorials and AI tools used strictly as learning and concept references — all code written, structured, and debugged independently
