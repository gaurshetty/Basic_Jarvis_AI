# Jarvis Voice Assistant

Jarvis is a Windows voice assistant built with Python and the OpenAI API. It listens through your microphone, transcribes your speech, generates a response using an OpenAI chat model, and reads the response aloud.

## Features

- Records speech from the default microphone
- Transcribes audio with OpenAI transcription
- Uses a conversational response model with context from earlier exchanges
- Converts responses into spoken audio
- Runs from the terminal with a simple Enter-to-talk workflow

## Requirements

- Windows with an available microphone and speaker or headset
- Python 3.10 or newer
- Internet access
- An OpenAI API account and API key
- Microphone and audio permissions enabled for Python or Windows Terminal

Python packages used by the project:

- `openai`
- `sounddevice`
- `soundfile`
- `numpy`
- `python-dotenv`

## Setup

1. Open PowerShell and change to the project directory:

```powershell
cd C:\Users\gajanan\Downloads\Generative_AI_from_scratch\vs_code_practice\jarvis
```

2. Create a virtual environment:

```powershell
python -m venv .venv
```

3. Activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, activate with Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

4. Upgrade pip and install the dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install python-dotenv
```

5. Create or update `.env` in the project root:

```dotenv
OPENAI_API_KEY=your_openai_api_key_here
```

Keep the API key private and do not commit `.env` to source control.

## Running the Application

With the virtual environment activated, run:

```powershell
python jarvis.py
```

The application will continue running until you stop it:

1. Press Enter to begin a recording.
2. Speak clearly into the microphone.
3. Wait for the spoken text and Jarvis's response to appear.
4. Jarvis will speak the response through the default audio output device.
5. Press `Ctrl+C` to exit.

## Configuration

The model names are configured in `jarvis.py`:

- `TRANSCRIBE_MODEL`
- `CHAT_MODEL`
- `SPEECH_MODEL`

The application uses `gpt-6-luna` for chat responses. This model must be available to the API key used in `.env`. If it is unavailable, update `CHAT_MODEL` to an OpenAI model available in your account. The application reads `OPENAI_API_KEY` automatically when `jarvis.py` starts.

## Troubleshooting

- **Missing API key:** Verify that `.env` contains `OPENAI_API_KEY` and that it is in the project root.
- **Microphone not found:** Confirm Windows has a default recording device and microphone access enabled.
- **No audio output:** Confirm Windows has a default playback device and the speakers are not muted.
- **Module not found:** Activate `.venv` and run `python -m pip install -r requirements.txt`.
- **Model or permission error:** Check your OpenAI account access, API key permissions, API usage limits, and configured model names.