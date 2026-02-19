# ---------------------------------------------
# Step 1a: Setup Text-to-Speech (TTS) using gTTS
# ---------------------------------------------

import platform            # Detects operating system (Windows / macOS / Linux)
import subprocess          # Runs system-level audio commands
from gtts import gTTS      # Google Text-to-Speech library
from playsound import playsound  # Plays audio on Windows


# ---------------------------------------------
# Function: Convert text to speech & auto-play
# ---------------------------------------------
def text_to_speech_with_gtts_new(input_text, output_filepath):
    language = 'en'
    # 👉 Language for speech synthesis (English)

    # Create gTTS audio object
    audioobj = gTTS(
        text=input_text,    # Text that should be converted to speech
        lang=language,      # Language code
        slow=False          # Normal speaking speed
    )

    # Save the speech audio as an MP3 file
    audioobj.save(output_filepath)

    # Detect operating system
    os_name = platform.system()

    try:
        # macOS audio playback
        if os_name == "Darwin":
            subprocess.run(['afplay', output_filepath])

        # Windows audio playback
        elif os_name == "Windows":
            playsound(output_filepath)

        # Linux audio playback
        elif os_name == "Linux":
            subprocess.run(['mpg123', output_filepath])

        # Unsupported OS
        else:
            raise OSError("Unsupported operating system")

    except Exception as e:
        # Handle any playback-related error
        print(f"An error occurred while trying to play the audio: {e}")


# ---------------------------------------------
# ❌ Testing code removed (as requested)
# ---------------------------------------------
# input_text = 'Hi, this is Subrat auto play testing'
# text_to_speech_with_gtts_new(input_text, 'gtts_testing.mp3')
