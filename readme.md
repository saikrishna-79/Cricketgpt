# 🏏 CricketGPT — Full Setup Guide (Backend + Frontend)

CricketGPT is an AI-powered cricket assistant built using FastAPI, LangChain, LangGraph, Gemini API, Wikipedia RAG, Cricbuzz scraping, React, Vite and TailwindCSS.

---

# 📁 Project Structure

Cricketgpt/
│
├── backend/
│   ├── main.py
│   ├── config.py
│   ├── requirements.txt
│   ├── .env
│   ├── __init__.py
│   │
│   ├── api/
│   │   ├── routes.py
│   │   └── __init__.py
│   │
│   ├── graph/
│   │   ├── graph.py
│   │   ├── llm_node.py
│   │   ├── rag_node.py
│   │   ├── router_node.py
│   │   ├── score_node.py
│   │   ├── schedule_node.py
│   │   ├── state_node.py
│   │   └── __init__.py
│   │
│   ├── rag/
│   │   ├── summarize.py
│   │   ├── wikipedia_fetch.py
│   │   └── __init__.py
│   │
│   └── tools/
│       ├── live_score.py
│       ├── player_stats.py
│       ├── schedule.py
│       ├── utils.py
│       └── __init__.py
│
└── frontend/
    ├── package.json
    ├── vite.config.js
    ├── tailwind.config.js
    ├── postcss.config.js
    ├── index.html
    │
    └── src/
        ├── main.jsx
        ├── App.jsx
        ├── index.css
        │
        ├── components/
        │   ├── ChatMessage.jsx
        │   ├── ChatInput.jsx
        │   ├── Sidebar.jsx
        │   ├── LiveMatchCard.jsx
        │   ├── PlayerCard.jsx
        │   └── Loader.jsx
        │
        ├── hooks/
        │   └── useChat.js
        │
        └── lib/
            └── api.js

---

# 🚀 Backend Setup (FastAPI + Gemini + RAG)

### 1. Navigate to Backend
cd Cricketgpt/backend

### 2. Create Virtual Environment
Windows:
python -m venv venv
venv\Scripts\activate

Mac/Linux:
python3 -m venv venv
source venv/bin/activate

### 3. Install Dependencies
pip install -r requirements.txt

If fails, install manually:
pip install fastapi "uvicorn[standard]" wikipedia requests beautifulsoup4 python-dotenv langchain langgraph langchain-google-genai pydantic

### 4. Create .env File
Inside backend/.env:
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY

Get key → https://aistudio.google.com/app/apikey

### 5. IMPORTANT: Run backend from project ROOT
cd D:\Cricketgpt
backend\venv\Scripts\activate
uvicorn backend.main:app --reload --port 8000

Backend now runs at:
http://localhost:8000

---

# 🧪 Test Backend in Postman

POST → http://localhost:8000/api/chat  
Headers:
Content-Type: application/json  

Body (raw → JSON):
{
  "message": "who won the 2011 world cup"
}

Expected output:
{
  "output": "India won the 2011 ICC Cricket World Cup..."
}

---

# 🎨 Frontend Setup (React + Vite + Tailwind)

### 1. Navigate to frontend
cd Cricketgpt/frontend

### 2. Install node modules
npm install

### 3. Run frontend
npm run dev

Frontend opens at:
http://localhost:5173

---

# 🧪 Test the full app

Ask queries like:
- today matches
- score india
- stats virat kohli
- explain dls
- history of IPL
- world cup winners

Frontend + Backend must work together.

---

# 🛠 Common Fixes

### 1. ModuleNotFoundError: No module named 'backend'
Fix:
- Run from root folder: D:\Cricketgpt
- Ensure these files exist:
  backend/__init__.py
  backend/api/__init__.py

### 2. CORS error
Add to main.py:

from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

### 3. Live score not working
Cricbuzz sometimes blocks temporarily → retry.

---

# ✔ Quick Commands (Cheat Sheet)

Backend:
cd Cricketgpt
backend\venv\Scripts\activate
uvicorn backend.main:app --reload --port 8000

Frontend:
cd Cricketgpt/frontend
npm install
npm run dev

Test:
POST http://localhost:8000/api/chat  

---

# 🎯 CricketGPT Ready to Use
Enjoy your AI-powered cricket assistant! 🏏🔥
Built using Gemini + FastAPI + LangChain + React.

"# Cricketgpt" 
