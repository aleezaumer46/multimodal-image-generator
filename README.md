# Multimodal AI Image Generator

A Streamlit text-to-image app powered by **Cloudflare Workers AI**. Type a prompt (or pick one of the sample prompts in the sidebar), choose a diffusion model, generate an image, and download the result as a PNG.

**Live demo:** [Open Streamlit App](https://multimodal-image-generator-gfsde5gu4rdzwvebaf7nqd.streamlit.app/)

## Screenshots

![Generated Sunset Over Snowy Mountains](images/demo.png)

![AI Image Generator UI](images/ui-demo.png)

## Features

- Switch between **SDXL Lightning (Fast)**, **Stable Diffusion XL Base 1.0**, and **DreamShaper 8 LCM**.
- 1-click sample prompts in the sidebar so you can test prompts quickly.
- Download generated images directly as PNG files.
- Accepts `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` from `.env` or directly in the sidebar.

## Running locally

```bash
git clone https://github.com/aleezaumer46/multimodal-image-generator.git
cd multimodal-image-generator
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your Cloudflare Workers AI credentials (or enter them in the sidebar):

```env
CLOUDFLARE_API_TOKEN=your_cloudflare_api_token_here
CLOUDFLARE_ACCOUNT_ID=your_cloudflare_account_id_here
```

Then start the app:

```bash
streamlit run app.py
```

## Tests

```bash
pytest -v
```
