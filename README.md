# AI Medical Agent with Interface — Shahab AI Hospital

Streamlit 'AI Hospital' interface powered by Google Gemini: symptom/health Q&A with PDF report export, text-to-speech answers, image input, and a Folium map for locating care.

**▶ Try it:** https://nexoraailabs.netlify.app/demos/ai-medical-agent/

Built by [Shahab Ullah Khattak](https://github.com/shahabk10) · [Nexora AI](https://nexoraailabs.netlify.app/)

## Features

- Gemini-powered health Q&A in a hospital-style dashboard
- PDF report generation (FPDF)
- Voice answers via gTTS; image upload support (Pillow)
- Folium map integration (streamlit-folium)
- Lottie-animated UI

## Tech stack

- Python 3.10+
- Streamlit (web UI)
- See `requirements.txt` for the full dependency list

## Run locally

```bash
git clone https://github.com/shahabk10/AI-Medical-Agent-with-Interface.git
cd AI-Medical-Agent-with-Interface
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Project structure

```
AI-Medical-Agent-with-Interface/
├── app.py
├── requirements.txt
├── src/
│   └── __init__.py
├── tests/
│   └── test_smoke.py
├── .gitignore
└── README.md
```

## Tests

```bash
pip install pytest
pytest -q
```

> **Disclaimer:** General information only — not medical advice, diagnosis or treatment. Consult a qualified healthcare professional; seek emergency care for urgent symptoms.

> **Configuration:** Requires your own Google Gemini API key via Streamlit secrets / environment variables.

## Author

Shahab Ullah Khattak — AI Engineer, Islamabad, Pakistan · [GitHub](https://github.com/shahabk10) · [Nexora AI](https://nexoraailabs.netlify.app/)
