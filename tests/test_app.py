from streamlit.testing.v1 import AppTest

from app import build_api_url


def test_build_api_url_formats_account_and_model():
    url = build_api_url("acc123", "@cf/bytedance/stable-diffusion-xl-lightning")
    assert url == "https://api.cloudflare.com/client/v4/accounts/acc123/ai/run/@cf/bytedance/stable-diffusion-xl-lightning"


def test_streamlit_ui_renders_and_validates_empty_prompt():
    at = AppTest.from_file("app.py").run(timeout=15)
    assert not at.exception

    gen_btn = next(b for b in at.button if "Generate Image" in b.label)
    gen_btn.click().run(timeout=15)
    assert not at.exception
    assert any("Please enter a prompt" in w.value for w in at.warning)
