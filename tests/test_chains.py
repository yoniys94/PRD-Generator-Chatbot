import pytest
from unittest.mock import patch, MagicMock
from prd_chatbot.src.chains import create_conversation_chain, ConversationState


def test_conversation_state():
    state = ConversationState()
    assert state.messages == []
    assert state.current_section is None
    assert state.template == "standard"
    assert state.prd_content == {}


def test_conversation_state_with_initial():
    state = ConversationState(
        template="agile",
        current_section="product_overview",
        prd_content={"product_overview": "# Test Content"},
    )
    assert state.template == "agile"
    assert state.current_section == "product_overview"
    assert "# Test Content" in state.prd_content["product_overview"]


@patch("prd_chatbot.src.chains.ChatGoogleGenerative")
def test_create_conversation_chain(mock_chat_class):
    mock_llm = MagicMock()
    mock_chat_class.return_value = mock_llm

    chain = create_conversation_chain(api_key="test-key", template="standard")
    assert chain is not None
    assert mock_chat_class.called