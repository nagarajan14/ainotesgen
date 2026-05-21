# 🎙️ AI-Based Meeting Assistant
### Auto Notes & Action Item Generation

> An intelligent meeting assistant that automatically transcribes audio recordings, generates concise summaries, extracts key discussion points, identifies action items, and captures decisions — powered by Whisper + Ollama Llama3.

---

## 🏗️ Project Architecture

```
ai-based-system/
├── backend/                 # Flask application core
│   ├── __init__.py
│   ├── app.py              # Flask app entry point
│   ├── config.py           # Centralized configuration
│   └── database.py         # SQLite database layer
│
├── api/                     # REST API endpoints
│   ├── __init__.py
│   └── routes.py           # API route definitions
│
├── utils/                   # AI & processing utilities
│   ├── __init__.py
│   ├── transcriber.py      # Whisper speech-to-text
│   └── summarizer.py       # LLM-powered analysis
│
├── templates/               # Jinja2 HTML templates
│   └── index.html          # Main dashboard
│
├── static/                  # Frontend assets
│   ├── css/
│   │   └── style.css       # Application styles
│   └── js/
│       └── app.js          # Frontend logic
│
├── frontend/                # Frontend components (future)
│   └── .gitkeep
│
├── uploads/                 # Temporary audio uploads
│   └── .gitkeep
│
├── .env.example             # Environment variables template
├── .env                     # Local environment (not committed)
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

---

## 🛠️ Tech Stack

| Layer            | Technology                      |
|------------------|---------------------------------|
| **Frontend**     | HTML5, CSS3, JavaScript (Vanilla) |
| **Backend**      | Flask (Python)                  |
| **Speech-to-Text** | OpenAI Whisper API + Local Whisper fallback |
| **AI Analysis**  | OpenAI GPT-4o-mini + Ollama Llama3 fallback |
| **Audio**        | FFmpeg                          |
| **Database**     | SQLite                          |

---

## 🚀 Quick Start

### 1. Clone & Setup
```bash
cd "ai based system"
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
cp .env.example .env
# Edit .env with your API keys
```

### 3. Install FFmpeg (if not already installed)
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg
```

### 4. Start Ollama (for local AI)
```bash
ollama serve
ollama pull llama3
```

### 5. Run the Application
```bash
python backend/app.py
```
Visit **http://127.0.0.1:5000** in your browser.

---

## 📋 Features (Planned)

- [x] Project scaffold & architecture
- [ ] Audio upload & validation
- [ ] Whisper speech-to-text transcription
- [ ] AI-powered meeting summary generation
- [ ] Key discussion points extraction
- [ ] Action items with assignees & deadlines
- [ ] Decision tracking
- [ ] Meeting history & search
- [ ] Export to PDF/Markdown
- [ ] Dark/Light theme toggle
- [ ] Manual transcript paste mode

---

## 📄 License

MIT License — Built for educational and productivity purposes.
