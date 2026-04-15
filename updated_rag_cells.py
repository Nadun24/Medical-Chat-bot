"""
Updated cells for your Jupyter notebook (research/trials.ipynb)
Copy these cells to replace the old ones

This approach works with your current langchain version and FREE Gemini API
"""

# ============================================================
# CELL 1: Load Gemini Model (replaces cell 0ea230f0)
# ============================================================
from gemini_wrapper import GeminiLLM
import os
from dotenv import load_dotenv

load_dotenv()

# Use custom GeminiLLM wrapper (works with free Gemini API)
chatModel = GeminiLLM(
    model_name="gemini-flash-latest",
    temperature=0.7,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

print("[OK] Gemini model loaded with custom wrapper!")


# ============================================================
# CELL 2: Run RAG Query (replaces cells 5fe48032 and efb32dcb)
# ============================================================

def ask_medical_chatbot(question):
    """
    Ask your medical chatbot a question using the RAG pipeline
    """
    # Retrieve relevant documents from Pinecone
    docs = retriever.invoke(question)

    # Combine retrieved documents into context
    context = "\n\n".join([doc.page_content for doc in docs])

    # Create prompt with context
    prompt = f"""You are a medical assistant. Use the following context to answer the question concisely in 2-3 sentences.

Context:
{context}

Question: {question}

Answer:"""

    # Generate answer using Gemini
    answer = chatModel._call(prompt)

    return {
        "question": question,
        "answer": answer,
        "source_documents": docs
    }

# Test it
question = "What is Acne?"
response = ask_medical_chatbot(question)
print(f"Question: {response['question']}")
print(f"Answer: {response['answer']}")
print(f"\nSources: {len(response['source_documents'])} documents retrieved")


# ============================================================
# CELL 3: Interactive Medical Chatbot
# ============================================================

# Try different questions
questions = [
    "What is Acne?",
    "How is acne treated?",
    "What causes acne?",
    "Who am I?"  # This will test your custom data (Nadun Sameera)
]

for q in questions:
    print("\n" + "="*60)
    response = ask_medical_chatbot(q)
    print(f"Q: {response['question']}")
    print(f"A: {response['answer']}")
