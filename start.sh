#!/bin/bash
# Start PRD Generator Chatbot

set -e

PROJECT_DIR="/home/aino/Documents/yoni/2026/Ai/LLM-Based_Tools_and_Gemini_AI/prd-chatbot"
cd "$PROJECT_DIR"

# Activate venv
if [ ! -d "venv" ]; then
    echo "❌ venv not found! Run: bash setup.sh"
    exit 1
fi

source venv/bin/activate

# Check .env
if [ ! -f ".env" ]; then
    echo "❌ .env file not found!"
    exit 1
fi

# Check if API key is still placeholder
if grep -q "your-api-key-here" .env; then
    echo "❌ API key not set in .env!"
    echo ""
    echo "Please edit .env file:"
    echo "  nano .env"
    echo ""
    echo "Replace 'your-api-key-here' with your actual Gemini API key"
    echo "Get your key from: https://aistudio.google.com/app/apikey"
    exit 1
fi

echo "✅ API key configured"
echo "🚀 Starting PRD Generator Chatbot..."
echo "📱 Open: http://localhost:8501"
echo "⏹️  Press Ctrl+C to stop"
echo ""

streamlit run app.py --server.port 8501 --server.address localhost
