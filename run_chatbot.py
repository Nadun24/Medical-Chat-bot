"""
Simple launcher script for the medical chatbot
Checks dependencies and starts the Flask app
"""

import sys
import os

print("=" * 60)
print("Medical Chatbot - Launcher")
print("=" * 60)

# Check Python version
print(f"\n[1] Python version: {sys.version}")

# Check required packages
print("\n[2] Checking required packages...")

required_packages = [
    'flask',
    'google.genai',
    'pinecone',
    'langchain_pinecone',
    'langchain_community',
    'dotenv'
]

missing = []
for package in required_packages:
    try:
        if package == 'dotenv':
            __import__('dotenv')
        else:
            __import__(package.replace('.', '/').split('/')[0])
        print(f"   ✓ {package}")
    except ImportError:
        print(f"   ✗ {package} - MISSING!")
        missing.append(package)

if missing:
    print(f"\n[ERROR] Missing packages: {', '.join(missing)}")
    print("Please install them using:")
    print("   pip install " + " ".join(missing))
    sys.exit(1)

print("[OK] All required packages found")

# Check .env file
print("\n[3] Checking .env file...")
if not os.path.exists('.env'):
    print("[ERROR] .env file not found!")
    print("Please create .env with your API keys")
    sys.exit(1)

from dotenv import load_dotenv
load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not PINECONE_API_KEY:
    print("[ERROR] PINECONE_API_KEY not found in .env")
    sys.exit(1)

if not GOOGLE_API_KEY:
    print("[ERROR] GOOGLE_API_KEY not found in .env")
    sys.exit(1)

print("[OK] API keys loaded")

# Check templates and static folders
print("\n[4] Checking project structure...")
if not os.path.exists('templates/index.html'):
    print("[ERROR] templates/index.html not found!")
    sys.exit(1)

if not os.path.exists('static/css/style.css'):
    print("[ERROR] static/css/style.css not found!")
    sys.exit(1)

if not os.path.exists('static/js/chat.js'):
    print("[ERROR] static/js/chat.js not found!")
    sys.exit(1)

print("[OK] All files present")

# Start the Flask app
print("\n[5] Starting Flask application...")
print("=" * 60)
print()

# Import and run the Flask app
try:
    from app import app, initialize_chatbot

    # Initialize chatbot
    if initialize_chatbot():
        print("\nFlask server starting...")
        print("Visit: http://127.0.0.1:5000")
        print("Press Ctrl+C to stop")
        print("=" * 60)
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("\n[ERROR] Failed to initialize chatbot")
        print("Please check:")
        print("  1. Pinecone index exists (run: python store_index.py)")
        print("  2. API keys are correct")
        sys.exit(1)

except KeyboardInterrupt:
    print("\n\nServer stopped by user")
except Exception as e:
    print(f"\n[ERROR] {str(e)}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
