import pytest
from prd_chatbot.src.export import (
    format_prd_markdown,
    generate_markdown_file,
    TEMPLATE_MARKDOWN_STRUCTURE,
)


def test_template_markdown_structure():
    assert "product_overview" in TEMPLATE_MARKDOWN_STRUCTURE
    assert "functional_requirements" in TEMPLATE_MARKDOWN_STRUCTURE
    assert "non_functional_requirements" in TEMPLATE_MARKDOWN_STRUCTURE
    assert "acceptance_criteria" in TEMPLATE_MARKDOWN_STRUCTURE


def test_format_prd_markdown():
    content = {
        "product_overview": "# Product Name\nTest Product",
        "functional_requirements": "## Features\nFeature 1",
    }
    result = format_prd_markdown(content, "Test Product", "standard")
    assert "# Product Name" in result or "Test Product" in result
    assert "##" in result or "#" in result


def test_format_prd_markdown_empty_content():
    content = {}
    result = format_prd_markdown(content, "Test Product", "standard")
    assert "Test Product" in result
    assert len(result) > 0
