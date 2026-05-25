import speech_recognition as sr
import pyttsx3
import webbrowser
import pyjokes
import sys
from groq import Groq
from musiclibrary import music_library
from dotenv import load_dotenv
import os

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")



#  TTS ENGINE


engine = pyttsx3.init()
engine.setProperty("rate", 190)
engine.setProperty("volume", 1.0)

voices = engine.getProperty("voices")
for v in voices:
    if "david" in v.name.lower() or "male" in v.name.lower() or "english" in v.name.lower():
        engine.setProperty("voice", v.id)
        break

def speak(text: str):
    clean = text.replace("*", "").replace("#", "").replace("_", "").replace("`", "")
    print(f"\n  Jarvis : {clean}\n")
    engine.say(clean)
    engine.runAndWait()



#  SPEECH RECOGNITION


recognizer = sr.Recognizer()
recognizer.energy_threshold         = 400
recognizer.dynamic_energy_threshold = False
recognizer.pause_threshold          = 0.4
recognizer.non_speaking_duration    = 0.2

def listen(label: str = "You") -> str:
    with sr.Microphone() as source:
        print(f"  [{label}] Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.2)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
        except sr.WaitTimeoutError:
            return ""

    try:
        text = recognizer.recognize_google(audio, language="en-IN")
        print(f"  {label} : {text}")
        return text.lower().strip()
    except sr.UnknownValueError:
        speak("Sorry sir, could you repeat that?")
        return ""
    except sr.RequestError:
        speak("Speech service unavailable, sir.")
        return ""



#  GROQ AI


ai_enabled  = False
groq_client = None

def init_ai():
    global ai_enabled, groq_client
    if not GROQ_API_KEY:
        return
    try:
        groq_client = Groq(api_key=GROQ_API_KEY)
        ai_enabled  = True
    except Exception as e:
        print(f"  [WARN] Groq init failed: {e}")

def ask_ai(query: str) -> str:
    try:
        response = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are Jarvis, an AI assistant. "
                        "Always address the user as Sir. "
                        "Give very short answers, 1 to 2 sentences only. "
                        "Never use bullet points, markdown, or emojis. "
                        "Be direct and natural."
                    )
                },
                {"role": "user", "content": query}
            ],
            max_tokens=100,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"  [ERROR] Groq: {e}")
        return "I had trouble reaching my AI core, sir."



#  WEBSITES


WEBSITES = {
    "facebook":  "https://www.facebook.com",
    "youtube":   "https://www.youtube.com",
    "google":    "https://www.google.com",
    "linkedin":  "https://www.linkedin.com",
    "github":    "https://www.github.com",
    "chatgpt":   "https://chat.openai.com",
    "claude":    "https://claude.ai",
    "gemini":    "https://gemini.google.com",
    "grok":      "https://grok.x.ai",
    "whatsapp":  "https://web.whatsapp.com",
}



#  COMMAND PROCESSOR


def process_command(cmd: str):

    # Open website
    if cmd.startswith("open "):
        site = cmd.replace("open ", "").strip()
        if site in WEBSITES:
            speak(f"Opening {site}, sir.")
            webbrowser.open(WEBSITES[site])
        else:
            speak(f"I don't have {site} in my list, sir.")
        return

    # Play music
    if cmd.startswith("play "):
        song = cmd.replace("play ", "").strip()
        matched = None
        for key in music_library:
            if key.lower() in song or song in key.lower():
                matched = key
                break
        if matched:
            speak(f"Playing {matched}, sir.")
            webbrowser.open(music_library[matched])
        else:
            speak(f"Could not find {song} in your library sir, searching YouTube.")
            webbrowser.open(f"https://www.youtube.com/results?search_query={song.replace(' ', '+')}")
        return

    # Joke
    if "joke" in cmd:
        speak(pyjokes.get_joke())
        return

    # Small talk
    if any(x in cmd for x in ["how are you", "how r you"]):
        speak("I am fine sir, how are you?")
        reply = listen()
        if reply:
            speak("How can I help you, sir?")
        return

    if any(x in cmd for x in ["what are you doing", "what r you doing"]):
        speak("Waiting for your command, sir.")
        return

    if any(x in cmd for x in ["who are you", "what are you", "introduce yourself"]):
        speak("I am Jarvis, your personal AI assistant, at your service sir.")
        return

    if any(x in cmd for x in ["thank you", "thanks"]):
        speak("Always a pleasure, sir.")
        return

    if any(x in cmd for x in ["good night", "goodbye", "bye", "shut down", "exit", "stop"]):
        speak("Goodbye sir, have a wonderful time.")
        sys.exit(0)

    # Groq AI fallback
    if ai_enabled:
        speak(ask_ai(cmd))
    else:
        speak("I am not sure about that sir. Please add your Groq API key for full AI support.")



#  MAIN LOOP


WAKE_WORDS = ["jarvis", "hey jarvis", "ok jarvis"]

def main():
    print("\n" + "=" * 50)
    print("   J.A.R.V.I.S  --  Personal AI Assistant")
    print("=" * 50 + "\n")

    init_ai()
    speak("Initializing Jarvis. Hello Sir.")

    while True:
        print("  Say Jarvis to activate...")
        wake = listen(label="Wake")
        if not wake:
            continue
        if not any(w in wake for w in WAKE_WORDS):
            continue

        speak("Yes Sir!")

        cmd = listen(label="Command")
        if not cmd:
            speak("I did not catch that, sir. Please try again.")
            continue

        process_command(cmd)

if __name__ == "__main__":
    main()