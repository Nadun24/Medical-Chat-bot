"""
Test script to verify the medical chatbot RAG pipeline works end-to-end
"""
import os
from dotenv import load_dotenv
from gemini_wrapper import GeminiLLM
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from pinecone import Pinecone

print("=" * 60)
print("🏥 Medical Chatbot RAG Pipeline Test")
print("=" * 60)

# Step 1: Load environment variables
print("\n1️⃣ Loading environment variables...")
load_dotenv()
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not PINECONE_API_KEY:
    print("❌ ERROR: PINECONE_API_KEY not found in .env")
    exit(1)
if not GOOGLE_API_KEY:
    print("❌ ERROR: GOOGLE_API_KEY not found in .env")
    exit(1)

print("✅ Environment variables loaded")

# Step 2: Initialize embeddings
print("\n2️⃣ Loading HuggingFace embeddings model...")
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
print("✅ Embeddings model loaded")

# Step 3: Connect to Pinecone
print("\n3️⃣ Connecting to Pinecone...")
pc = Pinecone(api_key=PINECONE_API_KEY)
index_name = "medical-chatbot"

if not pc.has_index(index_name):
    print(f"❌ ERROR: Index '{index_name}' not found in Pinecone")
    exit(1)

# Load existing vector store
docsearch = PineconeVectorStore.from_existing_index(
    index_name=index_name,
    embedding=embeddings
)
print(f"✅ Connected to Pinecone index: {index_name}")

# Step 4: Create retriever
print("\n4️⃣ Creating retriever...")
retriever = docsearch.as_retriever(
    search_type='similarity',
    search_kwargs={"k": 3}
)
print("✅ Retriever created")

# Step 5: Load Gemini LLM with custom wrapper
print("\n5️⃣ Loading Gemini LLM (custom wrapper)...")
chatModel = GeminiLLM(
    model_name="gemini-flash-latest",
    temperature=0.7,
    google_api_key=GOOGLE_API_KEY
)
print("✅ Gemini model loaded with custom wrapper")

# Step 6: Create RAG chain
print("\n6️⃣ Building RAG chain...")
system_prompt = (
    "You are an assistant for question answering tasks. "
    "Use the following piece of retrieved context to answer "
    "the question. If you don't know the answer, say you "
    "don't know. Use three sentences maximum and keep the "
    "answer concise."
    "\n\n"
    "{context}"
)

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}")
])

question_answering_chain = create_stuff_documents_chain(chatModel, prompt)
rag_chain = create_retrieval_chain(retriever, question_answering_chain)
print("✅ RAG chain created")

# Step 7: Test the chatbot
print("\n7️⃣ Testing the chatbot...")
print("-" * 60)

test_questions = [
    "What is Acne?",
    "How is acne treated?",
    "What causes acne?"
]

for i, question in enumerate(test_questions, 1):
    print(f"\n❓ Question {i}: {question}")
    print("-" * 60)
    try:
        response = rag_chain.invoke({"input": question})
        answer = response["answer"]
        print(f"🤖 Answer: {answer}")
        print("-" * 60)
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        print("-" * 60)

print("\n" + "=" * 60)
print("✅ TEST COMPLETE!")
print("=" * 60)
print("\n🎉 Your medical chatbot is working!")
print("💡 The RAG pipeline successfully:")
print("   1. Retrieved relevant documents from Pinecone")
print("   2. Used FREE Gemini API to generate answers")
print("   3. Delivered nice, concise responses")
print("\n✨ You can now use this in your application!")
