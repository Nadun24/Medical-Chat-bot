"""
Store medical documents in Pinecone vector database
This script loads PDFs, creates embeddings, and stores them in Pinecone
"""

from langchain_pinecone import PineconeVectorStore
import os
from src.helper import load_pdf_files, filter_to_minimal_docs, text_split, create_embeddings
from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

# Load environment variables
load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not PINECONE_API_KEY:
    raise ValueError("PINECONE_API_KEY not found in .env file")

os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY
os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

print("=" * 60)
print("Medical Chatbot - Store Documents in Pinecone")
print("=" * 60)

# Step 1: Load PDF files
print("\n[1] Loading PDF files from data/ directory...")
extracted_data = load_pdf_files(data="data/")
print(f"[OK] Loaded {len(extracted_data)} pages from PDF files")

# Step 2: Filter documents to minimal metadata
print("\n[2] Filtering documents...")
filter_data = filter_to_minimal_docs(extracted_data)
print(f"[OK] Filtered {len(filter_data)} documents")

# Step 3: Split documents into chunks
print("\n[3] Splitting documents into chunks...")
text_chunks = text_split(filter_data)
print(f"[OK] Created {len(text_chunks)} text chunks")

# Step 4: Create embeddings
print("\n[4] Loading embedding model...")
embeddings = create_embeddings()
print("[OK] Embedding model loaded (sentence-transformers/all-MiniLM-L6-v2)")

# Step 5: Connect to Pinecone
print("\n[5] Connecting to Pinecone...")
pc = Pinecone(api_key=PINECONE_API_KEY)
index_name = "medical-chatbot"

# Step 6: Create index if it doesn't exist
if not pc.has_index(index_name):
    print(f"[!] Index '{index_name}' not found. Creating new index...")
    pc.create_index(
        name=index_name,
        dimension=384,  # all-MiniLM-L6-v2 produces 384-dimensional embeddings
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1")
    )
    print(f"[OK] Index '{index_name}' created successfully")
else:
    print(f"[OK] Index '{index_name}' already exists")

# Get the index
index = pc.Index(index_name)

# Step 7: Store documents in Pinecone
print(f"\n[6] Storing {len(text_chunks)} chunks in Pinecone...")
print("[!] This may take a few minutes...")

# Create vector store and add documents
vectorstore = PineconeVectorStore(
    index=index,
    embedding=embeddings,
    text_key="text"
)

# Add all document chunks to Pinecone
vectorstore.add_documents(text_chunks)

print("[OK] All documents stored successfully in Pinecone!")

# Step 8: Verify the data
print("\n[7] Verifying stored data...")
docsearch = PineconeVectorStore.from_existing_index(
    index_name=index_name,
    embedding=embeddings
)

# Test search
test_results = docsearch.similarity_search("What is acne?", k=3)
print(f"[OK] Verification complete - Retrieved {len(test_results)} test documents")

print("\n" + "=" * 60)
print("SUCCESS! Documents stored in Pinecone")
print("=" * 60)
print(f"\nIndex name: {index_name}")
print(f"Total chunks: {len(text_chunks)}")
print(f"Embedding dimension: 384")
print(f"Metric: cosine")
print("\nYou can now use this index for your medical chatbot!")
