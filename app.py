import streamlit as st
import os
from brain_of_the_doctor import encode_image, analyze_image_with_query
from voice_of_the_patient import transcribe_with_groq
from voice_of_the_doctor import text_to_speech_with_gtts_new
import tempfile

system_prompt = """
You have to act as a professional doctor, I know you are not but this is for learning purpose.
What's in this image? Do you find anything medically wrong?
If you make a differential, suggest some remedies. Do NOT add numbers or special characters.
Keep response short (2 sentences), one paragraph, no markdown.
Begin your answer directly as if talking to a patient.
"""


st.title("🧑‍⚕️ AI Doctor with Voice & Vision")
st.write("Speak your symptoms and upload an image if needed.")

# ---- AUDIO INPUT ----
audio_file = st.audio_input("🎤 Speak to the doctor:")

# ---- IMAGE INPUT ----
image_file = st.file_uploader("📸 Upload an image", type=["jpg", "png", "jpeg"])

if st.button("Analyze"):
    if audio_file is None:
        st.error("Please record your voice.")
        st.stop()

    # Save microphone audio
    audio_path = "patient_audio.mp3"
    with open(audio_path, "wb") as f:
        f.write(audio_file.read())

    # ---- 1. Speech → Text ----
    st.write("📝 Transcribing your voice...")
    text = transcribe_with_groq(
        GROQ_API_KEY=os.environ.get("GROQ_API_KEY"),
        audio_filepath=audio_path,
        stt_model="whisper-large-v3"
    )
    st.success("Your speech: " + text)

    # ---- 2. Doctor Analyzes Image + Symptoms ----
    if image_file:
        st.write("🩺 Analyzing your image + symptoms...")
        encoded_img = encode_image(image_file)
        doctor_response = analyze_image_with_query(
            query=system_prompt + text,
            encoded_image=encoded_img,
            model="meta-llama/llama-4-scout-17b-16e-instruct"
        )
    else:
        doctor_response = "No image provided, but here is my response to your symptoms."

    st.write("### 👨‍⚕️ Doctor Says:")
    st.write(doctor_response)

    # ---- 3. Convert Doctor Response → Speech ----
    output_audio = tempfile.mktemp(suffix=".mp3")
    text_to_speech_with_gtts_new(
        input_text=doctor_response,
        output_filepath=output_audio
        )
    st.audio(output_audio)


    st.write("### 🔊 Doctor's Voice:")
    # st.audio(output_audio)
