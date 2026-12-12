from unittest.mock import MagicMock, patch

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
