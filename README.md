# PRD Generator Chatbot

AI-powered chatbot to generate professional SaaS Product Requirements Documents through interactive Q&A.

## Features

- **Interactive Q&A** - Guided conversation to collect PRD requirements
- **3 Template Options** - SaaS Standard, Agile, Enterprise
- **Google Gemini** - Powered by Google's LLM
- **Export to Markdown** - Download ready-to-use PRD documents
- **Web UI** - Streamlit-based interface
- **Colab Ready** - Run directly in Google Colab

## Quick Start (Local)

```bash
# 1. Clone & enter
cd prd-chatbot

# 2. Setup
bash setup.sh

# 3. Edit .env with your API key
nano .env  # Add GOOGLE_API_KEY=your-key

# 4. Run
bash start.sh
```

Open browser: http://localhost:8501

## Manual Setup

```bash
# Create venv
python3 -m venv venv
source venv/bin/activate

# Install
pip install -r requirements.txt

# Set API key
export GOOGLE_API_KEY="your-api-key"

# Run
streamlit run app.py
```

## Google Colab

Open `notebook/prd_generator.ipynb` in Google Colab and run cells in order.

## Project Structure

```
prd-chatbot/
├── app.py              # Streamlit main app
├── local_run.py        # Local runner
├── setup.sh            # Setup script
├── start.sh            # Start script
├── run_with_ngrok.py   # Ngrok tunnel helper
├── notebook/
│   └── prd_generator.ipynb  # Colab notebook
├── src/
│   ├── __init__.py
│   ├── prompts.py      # Prompt templates
│   ├── models.py       # Gemini model wrapper
│   ├── chains.py       # Conversation chain
│   └── export.py       # Export to Markdown
├── tests/
│   ├── test_chains.py
│   ├── test_prompts.py
│   ├── test_models.py
│   └── test_export.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Templates

| Template | Description |
|----------|-------------|
| **SaaS Standard** | Standard PRD with Overview, FunctionalReq, NonFunctionalReq, Acceptance Criteria |
| **SaaS Agile** | Agile-focused with User Stories, Feature List, Sprint Planning |
| **SaaS Enterprise** | Enterprise-grade with Technical Specs, Security, Compliance |

## Tech Stack

- **UI**: Streamlit
- **LLM**: Google Gemini (gemini-2.0-flash)
- **Deployment**: Local / Google Colab

## Getting API Key

1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Create API Key"
3. Copy and paste into `.env` file

## License

MIT
