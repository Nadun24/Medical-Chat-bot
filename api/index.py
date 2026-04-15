"""
Vercel serverless entry point
This file is required for Vercel to detect the Python application
"""

import sys
import os

# Add parent directory to path to import app
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# Import the Flask app and initialize
from app import app, initialize_chatbot

# Initialize chatbot on first import
try:
    initialize_chatbot()
    print("Chatbot initialized successfully!")
except Exception as e:
    print(f"Warning: Chatbot initialization error: {e}")

# Export for Vercel
# Vercel expects the app to be available at module level
handler = app
