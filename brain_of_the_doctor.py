# Step1: Setup GROQ API key
# Step2: Convert image to required format
# Step3: Setup Multimodal LLM


# ---------------------------------------------
# Step 1: Setup GROQ API key
# ---------------------------------------------
import os
from dotenv import load_dotenv

load_dotenv(override=True)
# 👉 Loads GROQ_API_KEY from .env into environment

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
# 👉 Fetch Groq API key securely (never hardcode keys)


# ---------------------------------------------
# Step 2: Convert image to Base64 format
# ---------------------------------------------
import base64

def encode_image(image_file):
    """
    Converts an uploaded image into base64 format.
    Required for sending images to Groq multimodal models.
    
    image_file: Streamlit UploadedFile (or file-like object)
    """
    image_file.seek(0)
    # 👉 Reset file pointer (important for Streamlit uploads)

    img_bytes = image_file.read()
    # 👉 Read raw image bytes

    return base64.b64encode(img_bytes).decode()
    # 👉 Encode bytes → base64 → string


# ---------------------------------------------
# Step 3: Setup Multimodal LLM (Text + Image)
# ---------------------------------------------
from groq import Groq

def analyze_image_with_query(query, model, encoded_image):
    """
    Sends a text query + image to a Groq multimodal model
    and returns the model's response.
    
    query: User question or instruction
    model: Groq multimodal model name
    encoded_image: Base64-encoded image string
    """

    # Initialize Groq client
    client = Groq(api_key=GROQ_API_KEY)

    # Construct multimodal message payload
    messages = [
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": query
                },
                {
                    "type": "image_url",
                    "image_url": {
                        # Image is passed as base64-encoded data URL
                        "url": f"data:image/jpeg;base64,{encoded_image}"
                    },
                },
            ],
        }
    ]

    # Call Groq multimodal LLM
    chat_completion = client.chat.completions.create(
        messages=messages,
        model=model
    )

    # Return only the generated text response
    return chat_completion.choices[0].message.content


# ---------------------------------------------
# ❌ Testing code removed (as requested)
# ---------------------------------------------
# image_path = "acne.jpg"
# encoded_image = encode_image(image_path)
# analyze_image_with_query(query, model, encoded_image)

