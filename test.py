from gtts import gTTS
from playsound import playsound

tts = gTTS("Hello, how can I help you?", lang="en")
tts.save("gtts_testing.mp3")

playsound("gtts_testing.mp3")
