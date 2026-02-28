# Role-based Chatbot — Flask + React + LangChain + Google Gemini

A full-stack AI chatbot application where the assistant's personality changes based on the **persona** you select. Built with a **Flask** REST API backend and a **React** single-page frontend.

> The chatbot uses **LangChain** with the **Google Gemini 2.5 Flash** model under the hood.

---

## Table of Contents

1. [Features](#1-features)
2. [Architecture Overview](#2-architecture-overview)
3. [Project Structure](#3-project-structure)
4. [Prerequisites](#4-prerequisites)
5. [Installation](#5-installation)
6. [Running the Application](#6-running-the-application)
7. [API Reference](#7-api-reference)
8. [Frontend Details](#8-frontend-details)
9. [Backend Details](#9-backend-details)
10. [Configuration](#10-configuration)
11. [Production Deployment](#11-production-deployment)
12. [Troubleshooting](#12-troubleshooting)

---

## 1. Features

- **Three distinct chatbot personas** — each driven by a different system prompt:
  | Persona | Behavior |
  |---------|----------|
  | **Brief** | Answers as concisely as possible — short and to the point |
  | **Curious** | Asks reflective follow-up questions to deepen the discussion |
  | **Vocabulary-rich** | Responds with advanced, uncommon vocabulary |

- **Real-time chat UI** with Markdown rendering in assistant messages
- **Per-persona conversation history** — switching personas preserves each conversation
- **Session management** — each browser tab gets its own isolated session
- **Clear conversation** — reset any persona's history with one click
- **Home page** — explains the app, the personas, and how it works before you start chatting
- **Responsive design** — works on desktop and mobile

---

## 2. Architecture Overview

```
┌──────────────────────┐         HTTP / JSON          ┌──────────────────────┐
│                      │  ──────────────────────────▸  │                      │
│   React Frontend     │                               │   Flask Backend      │
│   (localhost:3000)   │  ◂──────────────────────────  │   (localhost:5000)   │
│                      │                               │                      │
│  • HomePage           │                               │  • REST API routes   │
│  • PersonaSelector   │                               │  • ChatbotWithRole   │
│  • ChatWindow        │                               │  • LangChain chain   │
│  • ChatInput         │                               │  • Google Gemini LLM │
│  • ChatMessage       │                               │  • Session store     │
└──────────────────────┘                               └──────────────────────┘
```

**Data flow:**
1. Frontend creates a session (`POST /api/session`) on first load.
2. User selects a persona and types a message.
3. Frontend sends the message to `POST /api/chat` with the session ID and persona.
4. Backend looks up (or creates) a `ChatbotWithRole` for that session + persona.
5. The LangChain chain invokes the Gemini model with the full conversation history.
6. The response is returned to the frontend and rendered as Markdown.

---

## 3. Project Structure

```
.
├── backend/
│   ├── app.py                  # Flask API server (all routes + chatbot logic)
│   └── requirements.txt        # Python dependencies
│
├── frontend/
│   ├── package.json            # React app config (Create React App)
│   ├── public/
│   │   └── index.html          # HTML shell
│   └── src/
│       ├── index.js            # React entry point
│       ├── index.css           # Global CSS reset
│       ├── App.jsx             # Root component (page router + chat logic)
│       ├── App.css             # Layout styles
│       ├── api.js              # API helper functions (fetch wrappers)
│       └── components/
│           ├── HomePage.jsx    # Landing page with app explanation
│           ├── HomePage.css
│           ├── PersonaSelector.jsx   # Persona dropdown selector
│           ├── PersonaSelector.css
│           ├── ChatWindow.jsx  # Scrollable message list
│           ├── ChatWindow.css
│           ├── ChatMessage.jsx # Single message bubble (Markdown)
│           ├── ChatMessage.css
│           ├── ChatInput.jsx   # Text input + send button
│           └── ChatInput.css
│
├── requirements.txt            # Root-level Python deps (mirrors backend/)
└── README.md                   # This file
```

---

## 4. Prerequisites

| Tool | Version | Purpose |
|------|---------|---------|
| **Python** | 3.10+ | Flask backend |
| **Node.js** | 18+ | React frontend |
| **npm** | 9+ | Package management |
| **Google API Key** | — | Access to the Gemini 2.5 Flash model |

### Getting a Google API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Create a new API key or use an existing one.
3. Copy the key — you'll set it as an environment variable below.

---

## 5. Installation

### 5.1 Clone the repository

```bash
git clone <your-repo-url>
cd Chatbot_Langchain
```

### 5.2 Backend dependencies

```bash
cd backend
pip install -r requirements.txt
```

**Packages installed:**

| Package | Purpose |
|---------|---------|
| `flask` | Web framework for the REST API |
| `flask-cors` | Cross-Origin Resource Sharing (allows React on port 3000 to call Flask on port 5000) |
| `langchain-core` | LangChain core (prompts, output parsers, chain composition) |
| `langchain-google-genai` | LangChain integration for Google Generative AI (Gemini) |

### 5.3 Frontend dependencies

```bash
cd ../frontend
npm install
```

**Key packages:**

| Package | Purpose |
|---------|---------|
| `react` / `react-dom` | UI framework |
| `react-scripts` | Create React App toolchain (dev server, build, etc.) |
| `react-markdown` | Renders Markdown in assistant messages |

---

## 6. Running the Application

You need **two terminals**: one for the backend, one for the frontend.

### Terminal 1 — Backend

```bash
cd backend

# Set your Google API key
# PowerShell:
$env:GOOGLE_API_KEY="your-key-here"
# Bash / macOS / Linux:
export GOOGLE_API_KEY="your-key-here"

python app.py
```

Output:
```
 * Serving Flask app 'app'
 * Running on http://0.0.0.0:5000
```

### Terminal 2 — Frontend

```bash
cd frontend
npm start
```

Output:
```
Compiled successfully!
Local: http://localhost:3000
```

Open **http://localhost:3000** in your browser. You'll see the home page — click **"Start Chatting"** to enter the chat.

---

## 7. API Reference

Base URL: `http://localhost:5000`

### `GET /`

Health check.

**Response:**
```json
{ "status": "ok", "message": "Chatbot API is running" }
```

---

### `GET /api/personas`

Returns the list of available personas.

**Response:**
```json
[
  { "name": "Brief",           "description": "Answers are short and to the point." },
  { "name": "Curious",         "description": "Asks questions back and explores ideas." },
  { "name": "Vocabulary-rich", "description": "Uses advanced and uncommon vocabulary." }
]
```

---

### `POST /api/session`

Creates a new chat session.

**Request body:** none

**Response:**
```json
{ "session_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890" }
```

---

### `POST /api/chat`

Send a user message and receive the AI response.

**Request body:**
```json
{
  "session_id": "a1b2c3d4-...",
  "persona": "Brief",
  "message": "What is recursion?"
}
```

**Response:**
```json
{
  "response": "A function calling itself.",
  "messages": [
    { "role": "user",      "content": "What is recursion?" },
    { "role": "assistant", "content": "A function calling itself." }
  ]
}
```

**Errors (400):**
```json
{ "error": "session_id is required" }
{ "error": "message is required" }
{ "error": "Unknown persona: InvalidName" }
```

---

### `GET /api/messages`

Retrieve conversation history for a session + persona.

**Query parameters:**
| Param | Type | Description |
|-------|------|-------------|
| `session_id` | string | The session ID |
| `persona` | string | Persona name (default: `"Brief"`) |

**Response:**
```json
{
  "messages": [
    { "role": "user",      "content": "Hello" },
    { "role": "assistant", "content": "Hi." }
  ]
}
```

---

### `POST /api/clear`

Clear conversation history for a session + persona.

**Request body:**
```json
{
  "session_id": "a1b2c3d4-...",
  "persona": "Brief"
}
```

**Response:**
```json
{ "status": "ok" }
```

---

## 8. Frontend Details

### Pages

| Page | Route | Description |
|------|-------|-------------|
| **Home** | Default view | Landing page explaining the app, personas, how it works, and tech stack. Has a "Start Chatting" button. |
| **Chat** | After clicking Start | The main chat interface with persona selector, message list, and input. |

### Components

| Component | File | Props | Description |
|-----------|------|-------|-------------|
| `HomePage` | `HomePage.jsx` | `onStart` | Landing page with hero, persona cards, how-it-works steps, tech badges, and CTA button |
| `PersonaSelector` | `PersonaSelector.jsx` | `personas`, `selected`, `onSelect` | Dropdown to pick a persona; shows its description below |
| `ChatWindow` | `ChatWindow.jsx` | `messages`, `loading` | Scrollable container that renders message bubbles; auto-scrolls to bottom; shows "Thinking..." indicator |
| `ChatMessage` | `ChatMessage.jsx` | `role`, `content` | Single message bubble with avatar; renders content as Markdown via `react-markdown` |
| `ChatInput` | `ChatInput.jsx` | `onSend`, `disabled` | Text field + Send button; clears after submit; disabled while loading |

### API Helper (`api.js`)

All backend calls go through helper functions in `api.js`:

| Function | HTTP Call | Description |
|----------|-----------|-------------|
| `fetchPersonas()` | `GET /api/personas` | Load available personas |
| `createSession()` | `POST /api/session` | Create session on app boot |
| `sendMessage(sid, persona, msg)` | `POST /api/chat` | Send message and get reply |
| `fetchMessages(sid, persona)` | `GET /api/messages` | Load history when switching personas |
| `clearConversation(sid, persona)` | `POST /api/clear` | Wipe conversation |

The API base URL defaults to `http://localhost:5000` and can be overridden with the `REACT_APP_API_URL` environment variable.

---

## 9. Backend Details

### Key Classes

#### `ChatbotWithRole`

```python
class ChatbotWithRole:
    def __init__(self, llm, system_message: str = "")
    def chat(self, prompt: str) -> str
    def clear(self)
```

- Wraps a LangChain chain: `ChatPromptTemplate | LLM | StrOutputParser`
- Maintains full conversation history as a list of `(role, content)` tuples
- The system message (persona) is baked into the prompt template
- `chat()` appends the user message, invokes the chain, appends the AI response, and returns it
- `clear()` resets the conversation history

### Session Store

Sessions are stored **in-memory** in a Python dict:

```python
sessions = {
    "session-uuid": {
        "chatbots": { "Brief": <ChatbotWithRole>, ... },
        "messages": { "Brief": [{"role": "user", "content": "..."}, ...], ... }
    }
}
```

- Each session can have multiple personas active simultaneously
- Chatbots are lazily created on first message to that persona
- **Note:** Sessions are lost on server restart (in-memory only)

### LLM Configuration

| Setting | Value |
|---------|-------|
| Model | `gemini-2.5-flash` |
| Temperature | `0` (deterministic) |
| Auth | `GOOGLE_API_KEY` env variable |

---

## 10. Configuration

### Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `GOOGLE_API_KEY` | **Yes** | — | Google AI API key for Gemini |
| `REACT_APP_API_URL` | No | `http://localhost:5000` | Override the backend URL in the React app |

### Backend (Flask)

The server binds to `0.0.0.0:5000` by default. Modify the last line of `backend/app.py` to change:

```python
app.run(host="0.0.0.0", debug=True, port=5000)
```

### Frontend Proxy

In development, the React dev server proxies API requests to Flask via the `"proxy"` field in `frontend/package.json`:

```json
"proxy": "http://localhost:5000"
```

---

## 11. Production Deployment

### Build the React frontend

```bash
cd frontend
npm run build
```

This creates a `frontend/build/` directory with optimized static files.

### Serve with Flask (optional)

You can configure Flask to serve the built React app by adding to `backend/app.py`:

```python
from flask import send_from_directory

@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def serve_react(path):
    if path and os.path.exists(os.path.join("../frontend/build", path)):
        return send_from_directory("../frontend/build", path)
    return send_from_directory("../frontend/build", "index.html")
```

### Use a production WSGI server

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

---

## 12. Troubleshooting

| Problem | Cause | Solution |
|---------|-------|----------|
| "Could not connect to the backend" error in React | Flask not running | Start the backend: `cd backend && python app.py` |
| `GOOGLE_API_KEY` error | API key not set | Set `GOOGLE_API_KEY` env variable before starting Flask |
| Port 5000 already in use | Stale process | `Get-NetTCPConnection -LocalPort 5000` to find the PID, then `Stop-Process -Id <PID>` |
| Port 3000 already in use | Another React app | Kill the other process or use `PORT=3001 npm start` |
| CORS errors in browser console | `flask-cors` not installed | Run `pip install flask-cors` in the backend environment |
| Conversation lost after restart | In-memory session store | Expected behavior — sessions don't survive server restarts |
| Slow first response | Model cold start | Normal for Gemini API — subsequent messages are faster |

---

## License

This project is for educational and personal use.
