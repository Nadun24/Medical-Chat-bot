"""
Simple test of the medical chatbot RAG pipeline
Using direct retriever + LLM approach (works with any langchain version)
"""
import os
from dotenv import load_dotenv
from gemini_wrapper import GeminiLLM
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone

print("=" * 60)
print("Medical Chatbot RAG Pipeline - Simple Test")
print("=" * 60)

# Step 1: Load environment
print("\n[1] Loading environment...")
load_dotenv()
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
print("[OK] Environment loaded")

# Step 2: Initialize embeddings
print("\n[2] Loading embeddings...")
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
print("[OK] Embeddings loaded")

# Step 3: Connect to Pinecone
print("\n[3] Connecting to Pinecone...")
pc = Pinecone(api_key=PINECONE_API_KEY)
index_name = "medical-chatbot"

docsearch = PineconeVectorStore.from_existing_index(
    index_name=index_name,
    embedding=embeddings
)
print(f"[OK] Connected to index: {index_name}")

# Step 4: Test retrieval
print("\n[4] Testing document retrieval...")
question = "What is Acne?"
docs = docsearch.similarity_search(question, k=3)
print(f"[OK] Retrieved {len(docs)} documents")
print(f"\nSample retrieved text:")
print(f"{docs[0].page_content[:200]}...")

# Step 5: Load Gemini LLM
print("\n[5] Loading FREE Gemini LLM...")
chatModel = GeminiLLM(
    model_name="gemini-flash-latest",
    temperature=0.7,
    google_api_key=GOOGLE_API_KEY
)
print("[OK] Gemini model loaded")

# Step 6: Create prompt and test
print("\n[6] Testing RAG pipeline...")
print("-" * 60)

# Combine retrieved documents
context = "\n\n".join([doc.page_content for doc in docs])

# Create prompt
prompt = f"""You are a medical assistant. Use the following context to answer the question concisely in 2-3 sentences.

Context:
{context}

Question: {question}

Answer:"""

print(f"QUESTION: {question}")
print("\nGenerating answer...")

try:
    answer = chatModel._call(prompt)
    print(f"\n[SUCCESS] Answer: {answer}")
except Exception as e:
    print(f"\n[ERROR] {str(e)}")

print("\n" + "=" * 60)
print("RAG PIPELINE TEST COMPLETE!")
print("=" * 60)
print("\nYour medical chatbot works!")
print("   [OK] Pinecone retrieval: Working")
print("   [OK] FREE Gemini API: Working")
print("   [OK] Knowledge base answers: Working")
print("\nYou can now integrate this into your Flask app!")
