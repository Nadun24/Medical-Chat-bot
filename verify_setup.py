"""
Verification script for Medical Chatbot setup
Run this to check if everything is configured correctly
"""

import sys
print("=" * 60)
print("MEDICAL CHATBOT - ENVIRONMENT VERIFICATION")
print("=" * 60)

# 1. Check Python executable
print("\n1. Python Executable:")
print(f"   {sys.executable}")
if "medibot" in sys.executable.lower():
    print("   [OK] Using medibot environment")
else:
    print("   [WARNING] Not using medibot environment!")

# 2. Check Python version
print(f"\n2. Python Version:")
print(f"   {sys.version}")

# 3. Check critical packages
print("\n3. Checking Required Packages:")

packages_to_check = [
    "langchain",
    "langchain_pinecone",
    "langchain_community",
    "langchain_openai",
    "flask",
    "sentence_transformers",
    "pypdf",
    "dotenv",
    "pinecone"
]

missing_packages = []
installed_packages = []

for package in packages_to_check:
    try:
        if package == "dotenv":
            __import__("dotenv")
            module = sys.modules["dotenv"]
        else:
            module = __import__(package)
        version = getattr(module, "__version__", "unknown")
        print(f"   [OK] {package:25s} - version {version}")
        installed_packages.append(package)
    except ImportError:
        print(f"   [MISSING] {package:25s} - NOT INSTALLED")
        missing_packages.append(package)

# 4. Summary
print("\n" + "=" * 60)
print("SUMMARY:")
print("=" * 60)
print(f"[OK] Installed: {len(installed_packages)}/{len(packages_to_check)} packages")
if missing_packages:
    print(f"[MISSING] Missing: {len(missing_packages)} packages")
    print(f"\nMissing packages: {', '.join(missing_packages)}")
    print("\nTo install missing packages, run:")
    print("   pip install -r requirements.txt")
else:
    print("[SUCCESS] All packages are installed!")
    print("\nYou can now run your medical chatbot!")

# 5. Check .env file
print("\n" + "=" * 60)
print("ENVIRONMENT VARIABLES:")
print("=" * 60)
import os
from pathlib import Path

env_file = Path(__file__).parent / ".env"
if env_file.exists():
    print(f"[OK] .env file found at: {env_file}")
    from dotenv import load_dotenv
    load_dotenv()

    api_keys = {
        "PINECONE_API_KEY": os.getenv("PINECONE_API_KEY"),
        "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY")
    }

    for key, value in api_keys.items():
        if value:
            print(f"   [OK] {key:20s} - Set (hidden)")
        else:
            print(f"   [WARNING] {key:20s} - NOT SET")
else:
    print(f"[WARNING] .env file not found at: {env_file}")

print("\n" + "=" * 60)
