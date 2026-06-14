#!/bin/bash
# Setup script for PRD Generator Chatbot - local run

set -e

PROJECT_DIR="/home/aino/Documents/yoni/2026/Ai/LLM-Based_Tools_and_Gemini_AI/prd-chatbot"
cd "$PROJECT_DIR"

echo "=========================================="
echo "PRD Generator Chatbot - Local Setup"
echo "=========================================="

# Create venv if not exists
if [ ! -d "venv" ]; then
    echo ""
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate venv
echo ""
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "⬆️  Upgrading pip..."
pip install --upgrade pip -q

# Install requirements
echo ""
echo "📚 Installing dependencies..."
pip install -r requirements.txt -q

# Check .env
if [ ! -f ".env" ]; then
    echo ""
    echo "⚠️  .env file not found!"
    echo "Creating template .env file..."
    cat > .env << 'EOF'
GOOGLE_API_KEY=your-api-key-here
EOF
    echo ""
    echo "❗ Please edit .env and add your Gemini API key:"
    echo "   nano .env"
    exit 1
fi

# Check if API key is set
if grep -q "your-api-key-here" .env; then
    echo ""
    echo "❌ GOOGLE_API_KEY not set in .env!"
    echo "Please edit .env and add your actual Gemini API key:"
    echo "   nano .env"
    echo ""
    echo "Get your API key from: https://aistudio.google.com/app/apikey"
    exit 1
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "🚀 Starting Streamlit..."
echo "📱 Open http://localhost:8501 in your browser"
echo "⏹️  Press Ctrl+C to stop"
echo ""

# Run streamlit
streamlit run app.py --server.port 8501
