"""Prompt templates for PRD generation."""

from typing import Dict

TEMPLATES = {
    "standard": {
        "name": "SaaS Standard",
        "description": "Standard PRD template for SaaS products",
        "sections": [
            "product_overview",
            "functional_requirements",
            "non_functional_requirements",
            "acceptance_criteria",
        ],
    },
    "agile": {
        "name": "SaaS Agile",
        "description": "Agile-focused PRD with user stories and sprints",
        "sections": [
            "product_overview",
            "user_stories",
            "feature_list",
            "sprint_planning",
            "acceptance_criteria",
        ],
    },
    "enterprise": {
        "name": "SaaS Enterprise",
        "description": "Enterprise-grade PRD with detailed specifications",
        "sections": [
            "product_overview",
            "functional_requirements",
            "technical_specifications",
            "security_requirements",
            "compliance",
            "acceptance_criteria",
        ],
    },
}

SECTION_PROMPTS = {
    "product_overview": {
        "standard": """Generate the Product Overview section for a SaaS PRD. Include:
- Product Name
- Problem Statement
- Target Users
- Value Proposition

Ask clarifying questions if needed to make this section comprehensive.""",
        "agile": """Generate the Product Overview section for an Agile SaaS PRD. Include:
- Product Name
- Problem Statement
- Target Users
- MVP Definition

Ask clarifying questions if needed.""",
        "enterprise": """Generate the Product Overview section for an Enterprise SaaS PRD. Include:
- Product Name
- Executive Summary
- Problem Statement
- Target Users
- Value Proposition
- Market Analysis

Ask clarifying questions if needed.""",
    },
    "functional_requirements": {
        "standard": """Generate the Functional Requirements section. Include:
- User Stories (As a... I want... so that...)
- Feature List
- User Flows
- API Endpoints (if applicable)

Ask about key features and user workflows.""",
        "agile": """Generate the User Stories section. Use standard format:
- As a [user type], I want [feature] so that [benefit]

Generate at least 5 user stories covering core functionality.""",
        "enterprise": """Generate the Functional Requirements section with:
- Detailed feature specifications
- User roles and permissions
- Integration requirements
- Data models

Ask about technical integrations and data requirements.""",
    },
    "non_functional_requirements": {
        "standard": """Generate the Non-Functional Requirements section. Cover:
- Performance (response time, concurrency)
- Scalability
- Availability (SLA targets)
- Security

Ask about specific performance requirements or compliance needs.""",
        "agile": """Generate the Non-Functional Requirements section with agile focus:
- Definition of Done per feature
- Performance criteria for each sprint
- Testability requirements

Ask about sprint velocity expectations.""",
        "enterprise": """Generate Technical Specifications and Security Requirements:
- Infrastructure requirements
- Data retention policies
- Backup and disaster recovery
- Security standards (SOC2, ISO27001 if applicable)
- Compliance requirements (GDPR, HIPAA if applicable)

Ask about compliance certifications needed.""",
    },
    "acceptance_criteria": {
        "standard": """Generate the Acceptance Criteria section:
- Definition of Done per feature
- Success metrics (KPIs)
- Test scenarios
- Sign-off requirements

Ask about specific metrics or KPIs the product should track.""",
        "agile": """Generate Sprint Acceptance Criteria:
- Sprint goals
- Definition of Done
- Test coverage requirements
- Retrospective notes format

Ask about team's Definition of Done standards.""",
        "enterprise": """Generate Acceptance Criteria with enterprise rigor:
- Acceptance testing procedures
- Sign-off hierarchy
- Compliance verification
- Audit trail requirements

Ask about approval workflows and compliance verification.""",
    },
}


def get_system_prompt(template: str = "standard") -> str:
    """Get the system prompt for PRD generation."""
    template_info = TEMPLATES.get(template, TEMPLATES["standard"])
    return f"""You are an expert Product Requirements Document (PRD) generator specializing in SaaS products.
Your role is to guide Product Managers through creating comprehensive, professional PRD documents.

Current template: {template_info['name']}
Description: {template_info['description']}

Guidelines:
1. Ask one question at a time to gather information
2. When you have enough information for a section, generate that section
3. Use professional, concise language
4. Format output in clear Markdown
5. Mark sections clearly with headers (## Section Name)
6. When all sections are complete, provide the full PRD summary

Available sections for this template: {', '.join(template_info['sections'])}"""


def get_section_prompt(section: str, template: str = "standard") -> str:
    """Get the prompt for a specific PRD section."""
    section_prompts = SECTION_PROMPTS.get(section, {})
    return section_prompts.get(template, section_prompts.get("standard", ""))
