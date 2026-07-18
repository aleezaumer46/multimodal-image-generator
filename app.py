import os
import requests
import streamlit as st
from dotenv import load_dotenv
from PIL import Image
from io import BytesIO

# Load environment variables
load_dotenv()

API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")
ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")

if not API_TOKEN or not ACCOUNT_ID:
    st.error("Cloudflare API Token or Account ID not found in .env")
    st.stop()

API_URL = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/@cf/bytedance/stable-diffusion-xl-lightning"

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json",
}

st.set_page_config(page_title="AI Image Generator", page_icon="🎨")

st.title("🎨 AI Image Generator")
st.write("Generate AI images using Cloudflare Workers AI")

prompt = st.text_input("Enter your prompt")

if st.button("Generate Image"):

    if not prompt.strip():
        st.warning("Please enter a prompt.")

    else:
        with st.spinner("Generating image..."):

            response = requests.post(
                API_URL,
                headers=headers,
                json={
                    "prompt": prompt
                },
                timeout=120,
            )

            if response.status_code == 200:
                image = Image.open(BytesIO(response.content))
                st.image(image, caption="Generated Image", use_container_width=True)

            else:
                st.error(f"Error: {response.status_code}")
                st.code(response.text)