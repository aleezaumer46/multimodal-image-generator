from io import BytesIO
from unittest.mock import MagicMock, patch

from PIL import Image
from streamlit.testing.v1 import AppTest

from app import build_api_url, generate_image


def test_build_api_url_formats_account_and_model():
    url = build_api_url("acc123", "@cf/bytedance/stable-diffusion-xl-lightning")
    assert url == "https://api.cloudflare.com/client/v4/accounts/acc123/ai/run/@cf/bytedance/stable-diffusion-xl-lightning"


@patch("app.requests.post")
def test_generate_image_returns_bytes(mock_post):
    mock_resp = MagicMock()
    mock_resp.content = b"PNGDATA"
    mock_resp.raise_for_status.return_value = None
    mock_post.return_value = mock_resp

    data = generate_image("sunset", "tok", "acc")
    assert data == b"PNGDATA"
    mock_post.assert_called_once()


@patch("requests.post")
def test_streamlit_ui_sample_and_mocked_image(mock_post):
    buf = BytesIO()
    Image.new("RGB", (64, 64), color=(30, 144, 255)).save(buf, format="PNG")
    mock_resp = MagicMock()
    mock_resp.content = buf.getvalue()
    mock_resp.raise_for_status.return_value = None
    mock_post.return_value = mock_resp

    at = AppTest.from_file("app.py").run(timeout=15)
    assert not at.exception

    sample_btn = next(b for b in at.sidebar.button if "Use Sample 1" in b.label)
    sample_btn.click().run(timeout=15)
    at.sidebar.text_input[0].input("tok").run(timeout=15)
    at.sidebar.text_input[1].input("acc").run(timeout=15)

    gen_btn = next(b for b in at.button if "Generate Image" in b.label)
    gen_btn.click().run(timeout=15)
    assert not at.exception
    mock_post.assert_called_once()
