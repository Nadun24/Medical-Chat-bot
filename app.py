"""
Medical Chatbot Flask Application
A web-based medical assistant using Pinecone + Gemini AI
"""

from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from src.helper import create_embeddings
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone
from gemini_wrapper import GeminiLLM
from src.prompt import create_prompt

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'medical-chatbot-secret-key-2024')

# Initialize global variables
embeddings = None
docsearch = None
chatModel = None

def initialize_chatbot():
    """Initialize the chatbot components on startup"""
    global embeddings, docsearch, chatModel

    print("Initializing Medical Chatbot...")

    # Load embeddings
    print("[1] Loading embeddings model...")
    embeddings = create_embeddings()
    print("[OK] Embeddings loaded")

    # Connect to Pinecone
    print("[2] Connecting to Pinecone...")
    PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
    pc = Pinecone(api_key=PINECONE_API_KEY)
    index_name = "medical-chatbot"

    if not pc.has_index(index_name):
        print(f"[ERROR] Pinecone index '{index_name}' not found!")
        print("Please run store_index.py first to create the index.")
        return False

    docsearch = PineconeVectorStore.from_existing_index(
        index_name=index_name,
        embedding=embeddings
    )
    print("[OK] Pinecone connected")

    # Load Gemini LLM
    print("[3] Loading Gemini LLM...")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    chatModel = GeminiLLM(
        model_name="gemini-flash-latest",
        temperature=0.7,
        google_api_key=GOOGLE_API_KEY
    )
    print("[OK] Gemini LLM loaded")

    print("=" * 60)
    print("Medical Chatbot initialized successfully!")
    print("=" * 60)
    return True

def ask_medical_question(question):
    """
    Process a medical question using RAG pipeline

    Args:
        question (str): User's medical question

    Returns:
        dict: Response with answer and sources
    """
    try:
        # Retrieve relevant documents from Pinecone
        docs = docsearch.similarity_search(question, k=3)

        # Combine retrieved documents into context
        context = "\n\n".join([doc.page_content for doc in docs])

        # Create prompt with context
        prompt = create_prompt(context, question)

        # Generate answer using Gemini
        answer = chatModel._call(prompt)

        # Extract sources
        sources = [
            {
                "content": doc.page_content[:200] + "...",
                "source": doc.metadata.get("source", "Unknown")
            }
            for doc in docs
        ]

        return {
            "success": True,
            "question": question,
            "answer": answer
            # "sources": sources  # Removed - sources won't be displayed
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "answer": "I apologize, but I encountered an error processing your question. Please try again."
        }

# Routes
@app.route('/')
def home():
    """Home page route"""
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    """API endpoint to ask medical questions"""
    try:
        data = request.get_json()
        question = data.get('question', '').strip()

        if not question:
            return jsonify({
                "success": False,
                "error": "Please provide a question"
            }), 400

        # Process the question
        response = ask_medical_question(question)

        return jsonify(response)

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "chatbot_ready": chatModel is not None
    })

if __name__ == '__main__':
    # Initialize the chatbot before starting the server
    if initialize_chatbot():
        print("\nStarting Flask server...")
        port = int(os.environ.get('PORT', 5000))
        print(f"Visit: http://127.0.0.1:{port}")
        # Set debug=False for production deployment
        app.run(host='0.0.0.0', port=port, debug=False)
    else:
        print("\n[ERROR] Failed to initialize chatbot. Exiting...")
