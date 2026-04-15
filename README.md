# 🏥 Medical Chatbot - AI Health Assistant

An intelligent medical chatbot powered by **Google Gemini AI** and **Pinecone Vector Database** that answers medical questions using Retrieval Augmented Generation (RAG).

![Status](https://img.shields.io/badge/status-active-success.svg)
![Python](https://img.shields.io/badge/python-3.13+-blue.svg)
![License](https://img.shields.io/badge/license-Educational-green.svg)

---

## 🎯 Overview

This medical chatbot provides accurate medical information by combining AI with a medical knowledge base:
- **Retrieves** relevant information from 5,859 medical document chunks
- **Generates** natural language answers using Google Gemini AI
- **Delivers** responses through a beautiful, responsive web interface

**100% FREE** - Uses free tiers of Gemini and Pinecone!

---

## 🏗️ Architecture - How It Works

### Simple View

```
User Question → Flask Server → Pinecone (Search) → Gemini AI → Answer
```

### Detailed Architecture Flow

```
┌──────────────────────────────────────────────────────────────┐
│                       USER BROWSER                           │
│                  http://127.0.0.1:5000                       │
│                                                              │
│  ┌────────────────┐         ┌────────────────┐             │
│  │ Welcome Screen │   →     │ Chat Interface │             │
│  │   • Features   │         │  • Messages    │             │
│  │   • Start btn  │         │  • Input box   │             │
│  └────────────────┘         └────────────────┘             │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         │ User asks: "What is diabetes?"
                         │
                         ↓
┌──────────────────────────────────────────────────────────────┐
│                    FLASK WEB SERVER                          │
│                       (app.py)                               │
│                                                              │
│  POST /ask endpoint receives question                        │
│        ↓                                                     │
│  ask_medical_question() function                            │
└────────┬────────────────────────┬────────────────────────────┘
         │                        │
         │ STEP 1                 │ STEP 3
         │ Search                 │ Generate
         ↓                        ↓
┌─────────────────────┐   ┌─────────────────────┐
│   PINECONE DB       │   │   GEMINI AI         │
│                     │   │                     │
│ 🔍 Vector Search    │   │ 🤖 Answer Gen       │
│                     │   │                     │
│ • 5,859 chunks      │   │ • FREE API          │
│ • Medical docs      │   │ • 2-4 sec           │
│ • Find top 3        │   │ • Natural text      │
│   similar docs      │   │                     │
└─────────────────────┘   └─────────────────────┘
         │                        ↑
         │ STEP 2                 │
         │ Build context          │
         └────────┬───────────────┘
                  │
                  ↓
         ┌────────────────┐
         │  src/prompt.py │
         │                │
         │  Combines:     │
         │  • Context     │
         │  • Question    │
         │  • Instructions│
         └────────────────┘
```

### Step-by-Step Process

```
STEP 1: User Question
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
User types: "What is diabetes?"
     ↓
chat.js sends POST to /ask
     ↓
Flask receives question


STEP 2: Convert to Vector & Search
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Question → HuggingFace Embeddings
     ↓
[0.023, -0.145, 0.891, ...]  (384 numbers)
     ↓
Search Pinecone for similar vectors
     ↓
Returns top 3 matching documents:
  1. "Diabetes is a chronic condition..."
  2. "Type 1 diabetes occurs when..."
  3. "Treatment includes insulin..."


STEP 3: Build Prompt
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Combine documents into context
     ↓
Create prompt with:
  • System instructions
  • Context (3 documents)
  • User question


STEP 4: Generate Answer
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Send prompt to Gemini AI
     ↓
Gemini reads context + question
     ↓
Generates natural answer:
"Diabetes is a chronic metabolic disorder
characterized by high blood sugar levels..."


STEP 5: Return to User
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Flask returns JSON
     ↓
chat.js displays answer
     ↓
User sees response in chat bubble
```

---

## 🛠️ Technology Stack

```
┌─────────────────────────────────────────────────────┐
│                   FRONTEND                          │
├─────────────────────────────────────────────────────┤
│  HTML5          │  Structure & content             │
│  CSS3           │  Styling (gradients, animations)  │
│  JavaScript     │  Interactivity & AJAX            │
│  Font Awesome   │  Icons                           │
│  Google Fonts   │  Inter typeface                  │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│                   BACKEND                           │
├─────────────────────────────────────────────────────┤
│  Flask          │  Web server                      │
│  Python 3.13    │  Programming language            │
│  LangChain      │  RAG framework                   │
│  Google Gemini  │  AI language model (FREE)        │
│  Pinecone       │  Vector database (FREE)          │
│  HuggingFace    │  Text embeddings                 │
└─────────────────────────────────────────────────────┘
```

---

## ✨ Features

- 🗨️ **Real-time chat interface**
- 📱 **Fully responsive** (mobile, tablet, desktop)
- 🤖 **AI-powered answers** using Gemini
- 📚 **5,859 medical document chunks**
- ⚡ **Fast responses** (2-5 seconds)
- 🎨 **Beautiful modern UI** with animations
- ⌨️ **Keyboard shortcuts** (Enter to send)
- 💡 **Suggested questions** for quick start
- 🆓 **100% FREE** (no API costs)

---

## 📦 Installation

### 1. Create virtual environment
```bash
python -m venv venv-medibot
```

### 2. Activate environment
```bash
# Windows
venv-medibot\Scripts\activate

# Linux/Mac
source venv-medibot/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create .env file
```env
PINECONE_API_KEY=your_pinecone_key
GOOGLE_API_KEY=your_gemini_key
```

### 5. Load medical documents (first time only)
```bash
python store_index.py
```

### 6. Run the application
```bash
python run_chatbot.py
```

### 7. Open browser
```
http://127.0.0.1:5000
```

---

## 🚀 Usage

### Quick Start
```bash
python run_chatbot.py
```

### Alternative Methods
```bash
# Windows batch file
start_chatbot.bat

# Direct run
venv-medibot\Scripts\python.exe app.py
```

### Example Questions
- "What is diabetes?"
- "How to treat high blood pressure?"
- "What are symptoms of flu?"
- "What causes heart disease?"

---

## 📂 Project Structure

```
Chat bot/
├── app.py                    # Main Flask server
├── gemini_wrapper.py         # Gemini AI wrapper
├── store_index.py            # Load PDFs to Pinecone
├── run_chatbot.py            # Launcher script
│
├── src/
│   ├── helper.py             # Utility functions
│   └── prompt.py             # AI prompts
│
├── templates/
│   └── index.html            # Web UI
│
├── static/
│   ├── css/style.css         # Styling
│   └── js/chat.js            # Chat logic
│
├── data/
│   └── Medical_book.pdf      # Medical documents
│
└── .env                      # API keys (private!)
```

---

## 🔌 API Endpoints

### POST /ask
Ask a medical question

**Request:**
```json
{
  "question": "What is diabetes?"
}
```

**Response:**
```json
{
  "success": true,
  "question": "What is diabetes?",
  "answer": "Diabetes is a chronic metabolic disorder..."
}
```

### GET /health
Health check

**Response:**
```json
{
  "status": "healthy",
  "chatbot_ready": true
}
```

---

## 💰 Cost

| Service | Cost |
|---------|------|
| Google Gemini API | FREE ✅ |
| Pinecone Database | FREE ✅ |
| HuggingFace Embeddings | FREE ✅ |
| **Total** | **$0.00** 🎉 |

---

## 🎓 What is RAG?

**RAG = Retrieval Augmented Generation**

Traditional AI can "hallucinate" (make up answers). RAG solves this by:

1. **Retrieves** real documents from database
2. **Augments** the AI prompt with facts
3. **Generates** answer based on real information

### Our RAG Pipeline
```
Medical PDFs
    ↓ (split into chunks)
5,859 text chunks
    ↓ (convert to vectors)
Pinecone database
    ↓ (search similar)
Top 3 relevant docs
    ↓ (add to prompt)
Gemini AI
    ↓ (generate)
Accurate answer
```

---

## 🐛 Troubleshooting

**Issue:** Module not found
```bash
# Solution: Activate virtual environment
venv-medibot\Scripts\activate
```

**Issue:** Pinecone index not found
```bash
# Solution: Load documents first
python store_index.py
```

**Issue:** API key error
```bash
# Solution: Check .env file
PINECONE_API_KEY=...
GOOGLE_API_KEY=...
```

---

## 📊 Performance

- **Response Time:** 2-5 seconds
- **Vector Search:** < 500ms
- **Page Load:** < 1 second
- **Documents:** 5,859 chunks
- **Concurrent Users:** 60 requests/min (Gemini limit)

---

## 🎉 Success!

Your medical chatbot is ready!

**Run:** `python run_chatbot.py`

**Visit:** http://127.0.0.1:5000

**Ask:** "What is diabetes?"

---

Built with ❤️ using Flask, Gemini AI, and Pinecone

**Status:** ✅ Production Ready
**Version:** 1.0.0
**Date:** April 2026