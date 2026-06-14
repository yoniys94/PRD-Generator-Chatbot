import pytest
from unittest.mock import patch, MagicMock
from prd_chatbot.src.models import GeminiModelWrapper, generate_prd_response


def test_gemini_model_wrapper_init():
    wrapper = GeminiModelWrapper(model_name="gemini-pro", temperature=0.7)
    assert wrapper.model_name == "gemini-pro"
    assert wrapper.temperature == 0.7


@patch("prd_chatbot.src.models.genai")
def test_generate_prd_response(mock_genai):
    mock_model = MagicMock()
    mock_response = MagicMock()
    mock_response.text = "# Product Overview\n\nTest PRD content"
    mock_model.generate_content.return_value = mock_response
    mock_genai.GenerativeModel.return_value = mock_model

    response = generate_prd_response("Write a PRD", api_key="test-key")
    assert "# Product Overview" in response
    assert mock_model.generate_content.called
