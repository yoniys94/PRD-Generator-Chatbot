"""Script to run Streamlit app with ngrok tunneling."""

import subprocess
import sys
import time

def main():
    """Install dependencies and run Streamlit with ngrok."""

    print("=" * 50)
    print("PRD Generator Chatbot - Streamlit + Ngrok")
    print("=" * 50)

    # Install dependencies
    print("\n📦 Installing dependencies...")
    subprocess.check_call([
        sys.executable, "-m", "pip", "install",
        "streamlit>=1.28.0",
        "langchain>=0.1.0",
        "langchain-core>=0.1.0",
        "google-generativeai>=0.3.0",
        "google-genai>=0.8.0",
        "pyngrok>=7.0.0",
    ], stdout=subprocess.DEVNULL)

    # Get ngrok authtoken
    print("\n🔑 Ngrok Setup:")
    print("1. Go to https://ngrok.com/")
    print("2. Create free account")
    print("3. Copy your authtoken from dashboard")
    authtoken = input("\nEnter your ngrok authtoken: ").strip()

    if not authtoken:
        print("❌ Authtoken required!")
        return

    # Configure ngrok
    print("\n⚙️ Configuring ngrok...")
    subprocess.check_call(["ngrok", "config", "add-authtoken", authtoken])

    # Start ngrok tunnel
    print("\n🚀 Starting ngrok tunnel...")
    from pyngrok import ngrok

    # Terminate any existing tunnels
    ngrok.kill()

    # Create tunnel
    tunnel = ngrok.connect(addr=8501, proto="http", name="prd-chatbot")
    public_url = tunnel.public_url

    print("\n" + "=" * 50)
    print("🎉 PRD Generator Chatbot is running!")
    print("=" * 50)
    print(f"\n🌐 Public URL: {public_url}")
    print("\n📝 Open this URL in your browser to use the app")
    print("\n⏱️ Note: Ngrok free tier tunnels expire after 2 hours")
    print("   Restart this script if the tunnel disconnects")
    print("\nPress Ctrl+C to stop")
    print("=" * 50)

    # Run Streamlit
    print("\n📱 Starting Streamlit...")
    subprocess.check_call([
        sys.executable, "-m", "streamlit", "run",
        "app.py",
        "--server.port", "8501",
        "--server.headless", "true",
    ])


if __name__ == "__main__":
    main()
