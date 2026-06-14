"""Quick local runner for PRD Generator Chatbot."""

import os
import sys
from dotenv import load_dotenv


def main():
    """Run PRD Generator locally."""
    load_dotenv()

    if not os.environ.get("GOOGLE_API_KEY"):
        print("❌ GOOGLE_API_KEY not set!")
        print("Please set it in .env file or environment variable")
        sys.exit(1)

    print("✅ API Key loaded")
    print("🚀 Starting Streamlit...")
    print("📱 Open http://localhost:8501 in your browser")
    print("⏹️  Press Ctrl+C to stop\n")

    import subprocess
    subprocess.run([
        sys.executable, "-m", "streamlit", "run",
        os.path.join(os.path.dirname(__file__), "app.py"),
        "--server.port", "8501",
        "--server.address", "localhost",
    ])


if __name__ == "__main__":
    main()
