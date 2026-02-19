# -----------------------------
# Load environment variables
# -----------------------------
from dotenv import load_dotenv
load_dotenv(override=True)
# 👉 Loads variables from .env file (like GROQ_API_KEY) into the environment


# -----------------------------
# Import required libraries
# -----------------------------
import logging                     # For logging info & error messages
import speech_recognition as sr    # For microphone audio capture
from pydub import AudioSegment     # For audio format conversion
from io import BytesIO             # For handling audio in memory
import os                          # For environment variables
from groq import Groq              # Groq SDK for Speech-to-Text


# -----------------------------
# Configure logging format
# -----------------------------
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
# 👉 Shows timestamp, log level, and message in console


# -----------------------------
# Function to record audio from microphone
# -----------------------------
def record_audio(file_path, timeout=40, phrase_time_limit=10):
    recognizer = sr.Recognizer()
    # 👉 Creates a speech recognizer object

    try:
        # Use a specific microphone (device_index=1)
        with sr.Microphone(device_index=1) as source:
            recognizer.energy_threshold = 100
            # 👉 Minimum audio energy to consider speech

            recognizer.dynamic_energy_threshold = True
            # 👉 Automatically adjusts energy level based on environment

            logging.info("Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=2)
            # 👉 Listens to background noise for 2 seconds

            logging.info("🎤 Start speaking now...")
            audio_data = recognizer.listen(
                source,
                timeout=40,
                phrase_time_limit=10
            )
            # 👉 Listens to microphone input

            logging.info("Recording complete.")

            # Convert recorded audio to WAV format
            wav_data = audio_data.get_wav_data()

            # Load WAV data into pydub
            audio_segment = AudioSegment.from_wav(BytesIO(wav_data))

            # Export audio as MP3
            audio_segment.export(
                file_path,
                format="mp3",
                bitrate="128k"
            )

            logging.info(f"✔ Audio saved to {file_path}")

    except Exception as e:
        logging.error(f"❌ An error occurred: {e}")


# -----------------------------
# Record patient voice
# -----------------------------
record_audio("patient_voice_test_for_patient.mp3")
# 👉 Records voice and saves it as an MP3 file


# -----------------------------
# Function to transcribe audio using Groq Whisper
# -----------------------------
def transcribe_with_groq(stt_model, audio_filepath, GROQ_API_KEY):
    # Create Groq client with API key
    client = Groq(api_key=GROQ_API_KEY)

    # Open recorded audio file
    with open(audio_filepath, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model=stt_model,
            file=audio_file,
            language="en"
        )
        # 👉 Sends audio to Groq Whisper model for transcription

    return transcription.text
    # 👉 Returns only the text output


# -----------------------------
# Load API key & model details
# -----------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# 👉 Reads Groq API key from .env file

stt_model = "whisper-large-v3"
# 👉 High-accuracy speech-to-text model

audio_filepath = "patient_voice_test_for_patient.mp3"


# -----------------------------
# Perform transcription
# -----------------------------
transcription = transcribe_with_groq(
    stt_model,
    audio_filepath,
    GROQ_API_KEY
)

print("Transcription:", transcription)
# 👉 Prints the final recognized speech
