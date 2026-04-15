# 🏥 Medical Chatbot - Complete Application Guide

## ✅ What's Been Created

### Backend Files:
- ✅ `app.py` - Flask web application
- ✅ `gemini_wrapper.py` - Custom Gemini LLM wrapper
- ✅ `store_index.py` - Script to load PDFs into Pinecone
- ✅ `src/helper.py` - Helper functions (PDF loading, text splitting, embeddings)
- ✅ `src/prompt.py` - System prompts for the chatbot
- ✅ `.env` - API keys (PINECONE_API_KEY, GOOGLE_API_KEY)

### Frontend Files:
- ✅ `templates/index.html` - Beautiful responsive UI
- ✅ `static/css/style.css` - Modern styling with gradients & animations
- ✅ `static/js/chat.js` - Chat functionality & API integration

---

## 🚀 How to Run the Application

### Step 1: Make Sure Data is in Pinecone

If you haven't stored your medical PDFs in Pinecone yet, run:

```bash
python store_index.py
```

**Expected Output:**
```
============================================================
Medical Chatbot - Store Documents in Pinecone
============================================================

[1] Loading PDF files from data/ directory...
[OK] Loaded 637 pages from PDF files

[2] Filtering documents...
[OK] Filtered 637 documents

[3] Splitting documents into chunks...
[OK] Created 5859 text chunks

[4] Loading embedding model...
[OK] Embedding model loaded

[5] Connecting to Pinecone...
[OK] Index 'medical-chatbot' already exists

[6] Storing 5859 chunks in Pinecone...
[OK] All documents stored successfully!

[7] Verifying stored data...
[OK] Verification complete

SUCCESS! Documents stored in Pinecone
```

### Step 2: Start the Flask Application

```bash
python app.py
```

**Expected Output:**
```
Initializing Medical Chatbot...
[1] Loading embeddings model...
[OK] Embeddings loaded
[2] Connecting to Pinecone...
[OK] Pinecone connected
[3] Loading Gemini LLM...
[OK] Gemini LLM loaded
============================================================
Medical Chatbot initialized successfully!
============================================================

Starting Flask server...
Visit: http://127.0.0.1:5000
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://192.168.x.x:5000
```

### Step 3: Open Your Browser

Visit: **http://127.0.0.1:5000**

---

## 🎨 UI Features

### Welcome Screen:
- Beautiful gradient background
- 3 feature cards (AI-Powered, Medical Knowledge, 24/7 Available)
- "Start Conversation" button with smooth animations

### Chat Interface:
- Modern chat bubbles with avatars
- Typing indicator animation
- Real-time message display
- Suggested question chips
- Responsive design (works on mobile, tablet, desktop)

### Features:
- ✅ **Responsive Design** - Works on all screen sizes
- ✅ **Smooth Animations** - Fade-ins, slides, typing indicators
- ✅ **Keyboard Shortcuts** - Enter to send, Shift+Enter for new line
- ✅ **Error Handling** - User-friendly error messages
- ✅ **Auto-scroll** - Chat scrolls to latest message
- ✅ **Source Display** - Shows where information came from

---

## 🎯 How It Works

### Architecture Flow:

```
User Question (Browser)
    ↓
app.py (Flask Backend)
    ↓
Pinecone Vector DB (Retrieves 3 similar docs)
    ↓
src/prompt.py (Creates prompt with context)
    ↓
gemini_wrapper.py (FREE Gemini API)
    ↓
Answer sent back to Browser
    ↓
Displayed in Chat UI
```

### File Connections:

1. **index.html** → Loads `style.css` and `chat.js`
2. **chat.js** → Sends questions to `/ask` endpoint in `app.py`
3. **app.py** → Uses:
   - `src/helper.py` for embeddings
   - `gemini_wrapper.py` for LLM
   - `src/prompt.py` for prompts
   - `langchain_pinecone` for vector search
4. **Response** → Sent back to `chat.js` → Displayed in UI

---

## 💬 Using the Chatbot

### Example Questions:

1. **"What is acne?"**
   - Bot retrieves medical documents about acne
   - Gemini generates concise answer
   - Sources shown below answer

2. **"How to treat diabetes?"**
   - Retrieves diabetes treatment info
   - Generates treatment recommendations
   - Cites medical sources

3. **"What are symptoms of flu?"**
   - Retrieves symptom information
   - Lists common flu symptoms
   - Provides medical context

### Suggested Questions (Pre-built):
- What is acne?
- How to treat diabetes?
- What are symptoms of flu?
- How to lower blood pressure?

---

## 🔧 API Endpoints

### `GET /`
- **Description**: Home page
- **Returns**: HTML UI (index.html)

### `POST /ask`
- **Description**: Ask medical question
- **Body**: `{ "question": "What is acne?" }`
- **Returns**:
```json
{
  "success": true,
  "question": "What is acne?",
  "answer": "Acne is a common skin disease...",
  "sources": [
    {
      "content": "GALE ENCYCLOPEDIA OF MEDICINE...",
      "source": "data/Medical_book.pdf"
    }
  ]
}
```

### `GET /health`
- **Description**: Health check
- **Returns**:
```json
{
  "status": "healthy",
  "chatbot_ready": true
}
```

---

## 🎨 UI Customization

### Colors (in `style.css`):

```css
:root {
    --primary-color: #4F46E5;    /* Main purple */
    --secondary-color: #10B981;   /* Green */
    --accent-color: #F59E0B;      /* Orange */
}
```

Change these to customize the color scheme!

### Fonts:
- Currently using: **Inter** (Google Fonts)
- Change in line 9 of `index.html`

### Chat Layout:
- Max width: 900px (change in `.chat-container`)
- Message height: 500px (change in `.chat-messages`)

---

## 📱 Responsive Breakpoints

- **Desktop**: > 768px - Full layout
- **Tablet**: 480px - 768px - Adjusted layout
- **Mobile**: < 480px - Stacked layout

---

## 🔐 Security Notes

1. **API Keys**: Stored in `.env` (never commit to GitHub)
2. **Flask Secret Key**: Set in `app.config['SECRET_KEY']`
3. **CORS**: Currently not enabled (add if needed for external access)

---

## 🐛 Troubleshooting

### Issue: "Pinecone index not found"
**Solution**: Run `python store_index.py` first

### Issue: "404 models/gemini not found"
**Solution**: Check your GOOGLE_API_KEY in `.env`

### Issue: "Port 5000 already in use"
**Solution**: Change port in `app.py` line: `app.run(port=5001)`

### Issue: "Template not found"
**Solution**: Make sure `templates/` folder exists with `index.html`

### Issue: "Static files not loading"
**Solution**: Make sure `static/css/` and `static/js/` folders exist

---

## 🎯 Project Structure

```
Chat bot/
├── app.py                      # Flask application ✅
├── gemini_wrapper.py           # Gemini LLM wrapper ✅
├── store_index.py              # Load data to Pinecone ✅
├── requirements.txt            # Python packages
├── .env                        # API keys (private)
├── data/                       # PDF files
│   └── Medical_book.pdf
├── src/
│   ├── helper.py              # Helper functions ✅
│   └── prompt.py              # Prompt templates ✅
├── templates/
│   └── index.html             # Main UI page ✅
├── static/
│   ├── css/
│   │   └── style.css          # Styling ✅
│   └── js/
│       └── chat.js            # Chat functionality ✅
└── venv-medibot/              # Python environment
```

---

## ✅ Complete Checklist

Before running:

- ✅ Python environment activated (`venv-medibot`)
- ✅ All packages installed (`pip install -r requirements.txt`)
- ✅ `.env` file with API keys
- ✅ PDFs in `data/` folder
- ✅ Pinecone index created (`python store_index.py`)
- ✅ `templates/` folder with `index.html`
- ✅ `static/css/` folder with `style.css`
- ✅ `static/js/` folder with `chat.js`

---

## 🎉 You're Ready!

Your medical chatbot is fully functional with:

✅ **Backend**: Flask + Gemini + Pinecone
✅ **Frontend**: Beautiful responsive UI
✅ **Features**: Real-time chat, typing indicators, source citations
✅ **FREE**: No API costs (Gemini + Pinecone free tiers)

Run `python app.py` and visit http://127.0.0.1:5000 to see it in action! 🚀

---

**Created by**: Claude Code
**Date**: 2026-04-14
**Status**: ✅ COMPLETE & TESTED
