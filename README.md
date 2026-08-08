# 🚀 AI Career Connect

> **An end-to-end, AI-powered career guidance platform built with Flask, SQLite, Mistral AI, Voice Capabilities, and Dynamic Analytics.**

---

## 📌 Project Overview

**AI Career Connect** is a senior-grade web application that assists job seekers and career switchers with personalized career counseling, AI resume analysis, custom interview preparation, and step-by-step career roadmaps.

It fulfills the following core requirements:
1. **Flask Backend**: Modular Flask architecture using the Application Factory pattern (`create_app()`) and Flask Blueprints.
2. **SQLite Database**: Relational database persistence managed via SQLAlchemy ORM with Flask-Login authentication and migration support.
3. **Mistral API Integration**: Integration with Mistral AI (`mistral-large-latest`) for multi-turn chat, resume evaluation, interview question generation, and roadmap planning.
4. **Speech-to-Text (STT)**: Browser-native Web Speech API + server-side SpeechRecognition fallback for voice input.
5. **Text-to-Speech (TTS)**: Browser Web Speech API + server-side Google Text-to-Speech (`gTTS`) audio response generation.
6. **Dynamic Dashboard**: Interactive dashboard with real-time statistics, Chart.js usage visualization, resume score tracking, and recent activity feeds.

---

## 🛠️ Tech Stack

| Layer | Technology | Description |
|---|---|---|
| **Backend Framework** | Flask `3.1.1` | Python web framework with modular Blueprints |
| **Database** | SQLite + SQLAlchemy ORM `3.1.1` | Relational database storage |
| **Authentication** | Flask-Login `0.6.3` & Flask-Bcrypt `1.0.1` | Password hashing & session management |
| **AI LLM Engine** | Mistral AI SDK `1.6.0` | Mistral Large language model for career guidance |
| **Speech Processing** | Web Speech API & `gTTS` `2.5.4` | Voice-to-text & text-to-voice engines |
| **Resume Parsing** | `PyPDF2` `3.0.1` & `python-docx` `1.1.2` | Extracts text from PDF and DOCX uploads |
| **Frontend UI** | HTML5, Modern CSS3, Chart.js `4.4` | Dark mode responsive interface |
| **Testing** | `pytest` `8.3.5` & `pytest-flask` | Automated unit & integration testing |

---

## 📂 Detailed Folder Structure & Explanation

Below is the complete file tree and an explanation of why each folder and file exists in the codebase:

```
AI Career Connect/
│
├── app/                          # Main Application Package
│   ├── __init__.py               # App Factory (create_app) & blueprint registrations
│   ├── config.py                 # Configuration classes (Dev, Production, Testing)
│   ├── extensions.py             # Singleton instances of db, login_manager, bcrypt
│   │
│   ├── models/                   # Database ORM Schema (SQLAlchemy Models)
│   │   ├── __init__.py           # Exports User, Conversation, Message, Resume
│   │   ├── user.py               # User authentication model & password hashing
│   │   ├── conversation.py       # Chat session & message history tables
│   │   └── resume.py             # Uploaded resume metadata & AI score storage
│   │
│   ├── routes/                   # Flask Blueprints (HTTP Endpoints)
│   │   ├── __init__.py           # Routes package initialization
│   │   ├── auth.py               # User login, registration, logout routes
│   │   ├── chat.py               # AI chat interface & conversation routes
│   │   ├── speech.py             # Speech-to-text & text-to-speech endpoint handlers
│   │   ├── resume.py             # Resume upload & AI scoring routes
│   │   ├── interview.py          # Role-based interview question generator routes
│   │   ├── roadmap.py            # Career roadmap planner routes
│   │   └── dashboard.py          # Dynamic analytics & statistics routes
│   │
│   ├── services/                 # Business Logic Layer (Decoupled from HTTP)
│   │   ├── __init__.py           # Services package initialization
│   │   ├── mistral_service.py    # Mistral API client wrapper & system prompts
│   │   ├── speech_service.py     # Server-side speech-to-text & gTTS audio generation
│   │   ├── resume_service.py     # PDF/DOCX text extraction & ATS resume scoring
│   │   ├── interview_service.py  # Prompt engineering for custom interview questions
│   │   └── roadmap_service.py    # Career milestone & timeline generation logic
│   │
│   ├── templates/                # Server-Side Rendered Jinja2 HTML Templates
│   │   ├── base.html             # Main layout (sidebar, topbar, flash alerts)
│   │   ├── auth/                 # Login & Registration templates
│   │   │   ├── login.html
│   │   │   └── register.html
│   │   ├── chat/                 # AI Chat interface template
│   │   │   └── chat.html
│   │   ├── dashboard/            # Dynamic Analytics Dashboard template
│   │   │   └── dashboard.html
│   │   ├── resume/               # Resume upload drag-and-drop template
│   │   │   └── resume.html
│   │   ├── interview/            # Interview question generator template
│   │   │   └── interview.html
│   │   └── roadmap/              # Career roadmap template
│   │       └── roadmap.html
│   │
│   └── static/                   # Static Frontend Assets
│       ├── css/
│       │   └── style.css         # Global dark-theme CSS design system
│       ├── js/
│       │   ├── main.js           # UI utilities & flash message auto-dismiss
│       │   ├── chat.js           # Real-time chat UI, typing indicator, message bubbles
│       │   ├── speech.js         # Web Speech API recognition & TTS controls
│       │   └── dashboard.js      # Chart.js integration (doughnut & bar charts)
│       └── uploads/              # Local storage directory for uploaded resumes
│
├── instance/                     # SQLite Local Database Storage
│   └── career_connect.db         # Auto-created SQLite database file
│
├── tests/                        # Automated Pytest Suite
│   ├── __init__.py
│   ├── conftest.py               # Shared pytest fixtures & test database context
│   ├── test_auth.py              # Auth route tests
│   ├── test_chat.py              # Chat protection & message tests
│   └── test_services.py          # Resume scoring & business logic tests
│
├── .env                          # Local secrets (API Keys, Flask secrets) - gitignored
├── .env.example                  # Environment variable template
├── .gitignore                    # Version control ignore rules
├── requirements.txt              # Pinned Python package dependencies
├── run.py                        # Application entry point
└── README.md                     # Documentation
```

### 🏢 Why Each Folder Exists

* **`app/`**: Contains all core application code, separated from configuration and script runners.
* **`app/models/`**: Encapsulates database tables using SQLAlchemy ORM. Keeps data structure definition cleanly isolated.
* **`app/routes/`**: Implements Flask **Blueprints**, dividing the API and UI routes by feature (Auth, Chat, Resume, etc.).
* **`app/services/`**: Houses pure Python business logic (e.g., Mistral API calls, document text extraction, TTS conversion). This keeps route functions thin and unit-testable.
* **`app/templates/`**: Holds Jinja2 HTML templates organized into feature subfolders matching the routes.
* **`app/static/`**: Houses static assets (CSS design system, JS modules, uploads directory).
* **`instance/`**: Dedicated Flask folder for runtime data (SQLite database file `career_connect.db`) that is excluded from version control.
* **`tests/`**: Contains unit and integration tests using `pytest` to guarantee system reliability.

---

## ⚡ Quick Start Guide

### 1. Prerequisites
* **Python 3.10+** installed on your system.
* A **Mistral AI API Key** (get one at [console.mistral.ai](https://console.mistral.ai)).

### 2. Environment Setup

```bash
# Clone or navigate to the project directory
cd "AI Career connect"

# Create a virtual environment
python -m venv env

# Activate the virtual environment
# Windows (PowerShell):
.\env\Scripts\Activate.ps1
# macOS/Linux:
source env/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and fill in your keys:

```env
SECRET_KEY=your-custom-secret-key
FLASK_ENV=development
MISTRAL_API_KEY=your_actual_mistral_api_key
```

### 5. Run the Application

```bash
python run.py
```

Open your browser and navigate to: **`http://127.0.0.1:5000`**

---

## 🧪 Running Automated Tests

To execute the automated test suite with `pytest`:

```bash
pytest
```

---

## 🔌 API Endpoints Summary

| Blueprint | Method | Endpoint | Description |
|---|---|---|---|
| **Auth** | `GET, POST` | `/auth/login` | User login page & form handler |
| **Auth** | `GET, POST` | `/auth/register` | Account registration page & form handler |
| **Auth** | `GET` | `/auth/logout` | Ends user session and redirects to login |
| **Chat** | `GET` | `/chat/` | AI Chat interface |
| **Chat** | `POST` | `/chat/send` | Send user message to Mistral AI & retrieve response |
| **Chat** | `GET` | `/chat/history/<id>` | Fetch conversation history by ID |
| **Chat** | `DELETE` | `/chat/delete/<id>` | Delete conversation and messages |
| **Speech**| `POST` | `/speech/to-text` | Convert uploaded audio file to text transcript |
| **Speech**| `POST` | `/speech/to-speech` | Synthesize text into downloadable MP3 audio |
| **Resume**| `GET` | `/resume/` | Resume analyzer dashboard |
| **Resume**| `POST` | `/resume/upload` | Upload PDF/DOCX file |
| **Resume**| `POST` | `/resume/analyze/<id>`| Run AI ATS analysis and score calculation |
| **Interview**|`GET` | `/interview/` | Interview question generator page |
| **Interview**|`POST` | `/interview/generate` | Generate custom interview questions & hints |
| **Roadmap**|`GET` | `/roadmap/` | Career roadmap generator page |
| **Roadmap**|`POST` | `/roadmap/generate` | Generate step-by-step career transition plan |
| **Dashboard**|`GET`| `/dashboard/` | Dynamic user dashboard page |
| **Dashboard**|`GET`| `/dashboard/stats` | JSON API endpoint returning user statistics & activity |

---

## 📄 License

This project is licensed under the **MIT License**.
