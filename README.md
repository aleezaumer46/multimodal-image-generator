# 🎨 Multimodal AI Image Generator

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Cloudflare Workers AI](https://img.shields.io/badge/Cloudflare-Workers_AI-F38020?style=flat-square&logo=cloudflare&logoColor=white)
![Pytest](https://img.shields.io/badge/Tests-Pytest_Passing-22C55E?style=flat-square&logo=pytest&logoColor=white)

🚀 **Live Demo:** [Open AI Image Generator](https://multimodal-image-generator-gfsde5gu4rdzwvebaf7nqd.streamlit.app/)

A text-to-image generative AI web application built with **Streamlit** and **Cloudflare Workers AI**, allowing users to generate high-resolution images from natural-language prompts across multiple diffusion models and download the results as PNG files.

---

## 📸 Screenshots

### Generated Image Output
![AI Image Generator Output](images/demo.png)

### Studio Interface & Model Settings
![AI Image Generator UI](images/ui-demo.png)

---

## ✨ Features

- **Multiple Diffusion Models:** Switch between `SDXL Lightning (Fast)`, `Stable Diffusion XL Base 1.0`, and `DreamShaper 8 LCM`.
- **1-Click Sample Prompts:** Test prompts instantly from the sidebar.
- **PNG Download:** Download any generated image directly with a single click.
- **Flexible Credentials:** Automatically loads `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` from `.env` or accepts them in the sidebar.
- **Robust Error Handling:** Validates image payloads and handles HTTP timeouts and API errors cleanly.

---

## 📂 Project Structure

```text
multimodal-image-generator/
├── app.py               # Main Streamlit application & Cloudflare API client
├── tests/
│   └── test_app.py      # Unit tests for URL construction & API handling
├── images/
│   ├── demo.png         # Generated image output screenshot
│   └── ui-demo.png      # App interface & sidebar screenshot
├── pytest.ini           # Pytest configuration
├── requirements.txt     # Minimal Python dependencies
├── .env.example         # Environment variable template
├── .gitignore           # Git ignore rules
└── README.md            # Documentation
```

---

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/aleezaumer46/multimodal-image-generator.git
   cd multimodal-image-generator
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Cloudflare Workers AI credentials:**
   ```bash
   copy .env.example .env
   ```
   Fill in `.env` (or enter credentials directly in the sidebar):
   ```env
   CLOUDFLARE_API_TOKEN=your_cloudflare_api_token_here
   CLOUDFLARE_ACCOUNT_ID=your_cloudflare_account_id_here
   ```

4. **Run the app:**
   ```bash
   streamlit run app.py
   ```

---

## 🧪 Running Tests

```bash
pytest -v
```

---

## 👩‍💻 Author

**Aleeza Umer** — BSAI Student | AI & Machine Learning Enthusiast  
GitHub: [@aleezaumer46](https://github.com/aleezaumer46)
