"""LangChain conversation chain for PRD generation."""

from typing import Optional, Dict, List
from dataclasses import dataclass, field

from .prompts import get_system_prompt, TEMPLATES


@dataclass
class ConversationState:
    """State manager for PRD conversation."""

    messages: List[Dict[str, str]] = field(default_factory=list)
    current_section: Optional[str] = None
    template: str = "standard"
    prd_content: Dict[str, str] = field(default_factory=dict)
    sections_completed: List[str] = field(default_factory=list)

    def get_section_order(self) -> List[str]:
        """Get the ordered list of sections for current template."""
        template = TEMPLATES.get(self.template, TEMPLATES["standard"])
        return template["sections"]

    def get_next_section(self) -> Optional[str]:
        """Get the next section to work on."""
        sections = self.get_section_order()
        for section in sections:
            if section not in self.sections_completed:
                return section
        return None

    def advance_to_next_section(self):
        """Move to the next section."""
        self.current_section = self.get_next_section()


def create_conversation_chain(
    api_key: str,
    template: str = "standard",
):
    """Create a conversation chain for PRD generation."""

    from .models import generate_prd_response

    system_prompt = get_system_prompt(template)

    # Simple conversation manager
    conversation_history = [system_prompt]

    def chain(prompt: str) -> str:
        conversation_history.append(f"User: {prompt}")
        full_prompt = "\n\n".join(conversation_history)
        response = generate_prd_response(full_prompt, api_key)
        conversation_history.append(f"Assistant: {response}")
        return response

    return chain


def generate_section_content(
    section: str,
    template: str,
    api_key: str,
    context: Optional[str] = None,
) -> str:
    """Generate content for a specific PRD section."""

    from .models import generate_prd_response
    from .prompts import get_section_prompt

    section_prompt = get_section_prompt(section, template)

    if context:
        full_prompt = f"""Previous context:
{context}

Now generate content for the {section} section:

{section_prompt}"""
    else:
        full_prompt = section_prompt

    return generate_prd_response(full_prompt, api_key)
