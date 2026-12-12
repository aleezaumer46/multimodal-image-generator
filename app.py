from io import BytesIO
import os

from dotenv import load_dotenv
from PIL import Image
import requests
import streamlit as st


IMAGE_MODELS = {
    "SDXL Lightning (Fast)": "@cf/bytedance/stable-diffusion-xl-lightning",
    "Stable Diffusion XL Base 1.0": "@cf/stabilityai/stable-diffusion-xl-base-1.0",
    "DreamShaper 8 LCM": "@cf/lykon/dreamshaper-8-lcm",
}

SAMPLE_PROMPTS = [
    "Futuristic cyberpunk city at dusk with neon reflections on wet streets, ultra detailed",
    "Minimalist 3D render of a glowing neural network crystal on a dark studio background",
    "Watercolor landscape of misty northern mountains at sunrise, golden light",
]


def build_api_url(account_id: str, model_id: str) -> str:
    """Build the Cloudflare Workers AI text-to-image endpoint URL."""
    return f"https://api.cloudflare.com/client/v4/accounts/{account_id.strip()}/ai/run/{model_id}"


def generate_image(
    prompt: str,
    api_token: str,
    account_id: str,
    model_id: str = "@cf/bytedance/stable-diffusion-xl-lightning",
    timeout: int = 120,
) -> bytes:
    """Request image generation from Cloudflare Workers AI and return raw image bytes."""
    url = build_api_url(account_id, model_id)
    headers = {
        "Authorization": f"Bearer {api_token.strip()}",
        "Content-Type": "application/json",
    }
    response = requests.post(
        url,
        headers=headers,
        json={"prompt": prompt.strip()},
        timeout=timeout,
    )
    response.raise_for_status()
    return response.content


def main() -> None:
    load_dotenv()

    st.set_page_config(
        page_title="AI Image Generator",
        page_icon="🎨",
        layout="centered",
    )

    if "prompt_input" not in st.session_state:
        st.session_state.prompt_input = ""
    if "generated_image_bytes" not in st.session_state:
        st.session_state.generated_image_bytes = None
    if "last_prompt" not in st.session_state:
        st.session_state.last_prompt = ""

    with st.sidebar:
        st.header("⚙️ Generation Settings")
        api_token = st.text_input(
            "Cloudflare API Token",
            value=os.getenv("CLOUDFLARE_API_TOKEN", ""),
            type="password",
        )
        account_id = st.text_input(
            "Cloudflare Account ID",
            value=os.getenv("CLOUDFLARE_ACCOUNT_ID", ""),
            type="password",
        )
        selected_label = st.selectbox("Model", list(IMAGE_MODELS.keys()), index=0)
        selected_model = IMAGE_MODELS[selected_label]

        st.divider()
        st.subheader("✨ Sample Prompts")
        for idx, sample in enumerate(SAMPLE_PROMPTS, 1):
            if st.button(f"Use Sample {idx}", key=f"sample_{idx}", use_container_width=True):
                st.session_state.prompt_input = sample

    st.title("🎨 Multimodal AI Image Generator")
    st.write("Generate high-resolution AI images from text prompts using Cloudflare Workers AI.")

    prompt = st.text_area(
        "Enter your image prompt",
        key="prompt_input",
        height=110,
        placeholder="Describe the scene, lighting, camera style, and details...",
    )

    if st.button("🚀 Generate Image", type="primary", use_container_width=True):
        if not prompt.strip():
            st.warning("Please enter a prompt.")
        elif not api_token.strip() or not account_id.strip():
            st.error(
                "Cloudflare credentials not found. Add `CLOUDFLARE_API_TOKEN` and "
                "`CLOUDFLARE_ACCOUNT_ID` in `.env` or enter them in the sidebar."
            )
        else:
            with st.spinner("Generating image..."):
                try:
                    img_bytes = generate_image(
                        prompt=prompt,
                        api_token=api_token,
                        account_id=account_id,
                        model_id=selected_model,
                    )
                    # Validate image bytes can be decoded cleanly
                    Image.open(BytesIO(img_bytes)).verify()
                    st.session_state.generated_image_bytes = img_bytes
                    st.session_state.last_prompt = prompt.strip()
                except requests.HTTPError as err:
                    st.error(f"API Error: {err}")
                except Exception as err:
                    st.error(f"Failed to generate image: {err}")

    if st.session_state.generated_image_bytes:
        image = Image.open(BytesIO(st.session_state.generated_image_bytes))
        st.image(image, caption=st.session_state.last_prompt or "Generated Image", use_container_width=True)
        st.download_button(
            "📥 Download Generated Image (PNG)",
            data=st.session_state.generated_image_bytes,
            file_name="generated_image.png",
            mime="image/png",
            use_container_width=True,
        )


if __name__ == "__main__":
    main()
