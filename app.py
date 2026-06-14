"""PRD Generator Chatbot - Streamlit UI Application."""

import streamlit as st
import os
from datetime import datetime

from src.prompts import TEMPLATES
from src.chains import create_conversation_chain, ConversationState
from src.export import generate_markdown_file


def main():
    """Main Streamlit application."""

    st.set_page_config(
        page_title="PRD Generator Chatbot",
        page_icon="📝",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Initialize session state
    if "conversation_state" not in st.session_state:
        st.session_state.conversation_state = ConversationState()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "chain" not in st.session_state:
        st.session_state.chain = None

    if "prd_content" not in st.session_state:
        st.session_state.prd_content = {}

    if "product_name" not in st.session_state:
        st.session_state.product_name = ""

    if "template" not in st.session_state:
        st.session_state.template = "standard"

    # Sidebar configuration
    st.sidebar.title("PRD Generator")
    st.sidebar.markdown("---")

    st.sidebar.subheader("⚙️ Configuration")

    api_key = st.sidebar.text_input(
        "🔑 Google Gemini API Key",
        type="password",
        help="Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey)",
    )

    template = st.sidebar.selectbox(
        "📋 PRD Template",
        options=list(TEMPLATES.keys()),
        format_func=lambda x: TEMPLATES[x]["name"],
    )

    st.sidebar.markdown("---")
    st.sidebar.markdown(f"**📝 {TEMPLATES[template]['name']}**")
    st.sidebar.caption(TEMPLATES[template]["description"])

    sections = TEMPLATES[template]["sections"]
    st.sidebar.markdown("**Sections:**")
    for section in sections:
        st.sidebar.markdown(f"- 📄 {section.replace('_', ' ').title()}")

    # Initialize chain when API key is provided
    if api_key and api_key != st.session_state.get("saved_api_key", ""):
        st.session_state.saved_api_key = api_key
        st.session_state.chain = create_conversation_chain(api_key=api_key, template=template)
        st.session_state.template = template
        st.session_state.conversation_state = ConversationState(template=template)
        st.session_state.messages = []
        st.success("✅ Chatbot initialized successfully!")

    # Main content area
    st.title("📝 PRD Generator Chatbot")
    st.markdown("**AI-powered chatbot to generate professional SaaS Product Requirements Documents**")

    if not api_key:
        st.warning("⚠️ Please enter your Google Gemini API Key in the sidebar to start.")
        st.info("💡 Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey)")
        return

    # Chat interface
    st.markdown("---")
    st.subheader("💬 Chat")

    # Display messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "timestamp" in message:
                st.caption(f"🕐 {message['timestamp']}")

    # Chat input
    if prompt := st.chat_input("Type your message...", disabled=st.session_state.chain is None):
        user_message = {
            "role": "user",
            "content": prompt,
            "timestamp": datetime.now().strftime("%H:%M"),
        }
        st.session_state.messages.append(user_message)

        with st.chat_message("user"):
            st.markdown(prompt)
            st.caption(f"🕐 {user_message['timestamp']}")

        # Generate response
        if st.session_state.chain:
            with st.chat_message("assistant"):
                with st.spinner("🤔 Generating response..."):
                    response = st.session_state.chain(prompt)
                    st.markdown(response)
                    st.caption(f"🕐 {datetime.now().strftime('%H:%M')}")

            assistant_message = {
                "role": "assistant",
                "content": response,
                "timestamp": datetime.now().strftime("%H:%M"),
            }
            st.session_state.messages.append(assistant_message)

    # PRD Preview section
    if st.session_state.messages:
        st.markdown("---")
        st.subheader("📄 PRD Preview")

        # Option to collect content
        col1, col2 = st.columns(2)

        with col1:
            product_name = st.text_input(
                "Product Name",
                value=st.session_state.product_name,
                placeholder="Enter your product name",
            )
            if product_name:
                st.session_state.product_name = product_name

        with col2:
            if st.button("📋 Save to PRD Content"):
                # Simple parsing - add last assistant response as content
                for msg in reversed(st.session_state.messages):
                    if msg["role"] == "assistant":
                        section_key = st.session_state.template
                        if section_key not in st.session_state.prd_content:
                            st.session_state.prd_content[section_key] = msg["content"]
                            st.success("✅ Content saved!")
                            break

        # Display collected content
        if st.session_state.prd_content:
            for section, content in st.session_state.prd_content.items():
                with st.expander(f"📄 {section.replace('_', ' ').title()}"):
                    st.markdown(content)

    # Export section
    st.markdown("---")
    st.subheader("📥 Export PRD")

    if not st.session_state.product_name:
        st.info("👆 Enter a product name above to enable export.")
    else:
        if st.button("📥 Generate & Download PRD", type="primary"):
            markdown_content, filename = generate_markdown_file(
                st.session_state.prd_content,
                st.session_state.product_name,
                st.session_state.template,
            )

            st.download_button(
                label="⬇️ Download as Markdown",
                data=markdown_content,
                file_name=filename,
                mime="text/markdown",
            )

            st.success(f"✅ PRD generated: {filename}")

            # Show preview
            st.markdown("**Preview:**")
            st.markdown(markdown_content)

    # Footer
    st.markdown("---")
    st.caption("Built with Streamlit • Powered by Google Gemini")


if __name__ == "__main__":
    main()
