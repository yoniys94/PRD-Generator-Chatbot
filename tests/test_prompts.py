import pytest
from prd_chatbot.src.prompts import (
    get_system_prompt,
    get_section_prompt,
    TEMPLATES,
)


def test_get_system_prompt():
    prompt = get_system_prompt("standard")
    assert "PRD" in prompt
    assert "SaaS" in prompt
    assert len(prompt) > 100


def test_get_section_prompt():
    prompt = get_section_prompt("product_overview", "standard")
    assert "Product Name" in prompt or "product" in prompt.lower()


def test_templates_exist():
    assert "standard" in TEMPLATES
    assert "agile" in TEMPLATES
    assert "enterprise" in TEMPLATES


def test_standard_template_has_required_sections():
    template = TEMPLATES["standard"]
    assert "product_overview" in template["sections"]
    assert "functional_requirements" in template["sections"]
    assert "non_functional_requirements" in template["sections"]
    assert "acceptance_criteria" in template["sections"]
