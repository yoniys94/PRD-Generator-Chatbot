"""Google Gemini model wrapper for PRD generation."""

import os
from typing import Optional

try:
    from google import genai as new_genai
    NEW_GENAI = True
except ImportError:
    NEW_GENAI = False
    try:
        import google.generativeai as old_genai
    except ImportError:
        old_genai = None


def generate_prd_response(prompt: str, api_key: Optional[str] = None) -> str:
    """Generate PRD content using Gemini."""
    if not api_key:
        api_key = os.environ.get("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable not set")

    if NEW_GENAI:
        # New google-genai package (v0.8+)
        client = new_genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt,
            config={"temperature": 0.7, "top_p": 0.9, "max_output_tokens": 2048},
        )
        return response.text
    else:
        # Old google-generativeai package
        old_genai.configure(api_key=api_key)
        model = old_genai.GenerativeModel("gemini-pro")
        generation_config = {
            "temperature": 0.7,
            "top_p": 0.9,
            "max_output_tokens": 2048,
        }
        response = model.generate_content(prompt, generation_config=generation_config)
        return response.text
