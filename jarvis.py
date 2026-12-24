import io
import sounddevice as sd
import soundfile as sf
from openai import OpenAI
from dotenv import load_dotenv

# load env variables
load_dotenv()
# OpenAI Client
client = OpenAI()

# Models
TRANSCRIBE_MODEL = "gpt-4o-mini-transcribe"
CHAT_MODEL = "gpt-6-luna"
SPEECH_MODEL = "gpt-4o-mini-tts"

# Jarvis personality
JARVIS = (
    "You are Jarvis, a highly intelligent British butler AI. "
    "Call me sir. Answer in two short sentences."
)

last_id = None


# Listen to microphone
def listen():
    print("Listening...")
    audio = sd.rec(64000, samplerate=16000, channels=1, dtype="int16")
    sd.wait()
    wav = io.BytesIO()
    sf.write(wav, audio, 16000, format="WAV")
    wav.seek(0)
    r = client.audio.transcriptions.create(
        model=TRANSCRIBE_MODEL,
        file=("audio.wav", wav, "audio/wav")
    )
    return r.text


# Think using OpenAI
def think(text):
    global last_id
    r = client.responses.create(
        model=CHAT_MODEL,
        input=text,
        instructions=JARVIS,
        previous_response_id=last_id,
        reasoning={"effort": "low"}
    )
    last_id = r.id
    return r.output_text


# Speak using OpenAI
def speak(text):
    r = client.audio.speech.create(
        model=SPEECH_MODEL,
        voice="ash",
        input=text,
        instructions="Speak in a calm, dry British butler style.",
        response_format="wav"
    )
    wav = io.BytesIO(r.content)
    sound, rate = sf.read(wav, dtype="float32")
    sd.play(sound, rate)
    sd.wait()


# Main Jarvis loop
while True:
    try:
        input("\nPress Enter and talk (Ctrl+C to exit) ")
        text = listen()
        if not text.strip():
            print("Jarvis: I didn't hear anything, sir.")
            continue
        print("You:", text)
        answer = think(text)
        print("Jarvis:", answer)
        speak(answer)

    except KeyboardInterrupt:
        print("\nJarvis shutting down. Goodbye, sir!")
        break

    except Exception as e:
        print("Error:", e)
