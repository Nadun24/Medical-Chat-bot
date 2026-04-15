# VS Code + Conda Environment Setup Guide

## Current Status
- **Project**: Medical Chatbot
- **Conda Environment**: `medibot`
- **Location**: `C:\Users\Nadun Sameera\.conda\envs\medibot`

## Step-by-Step Setup

### Step 1: Verify Conda Installation
Open a **NEW** VS Code Terminal (Ctrl + `) and run:
```bash
conda --version
```

**If conda is not recognized:**
```bash
# Initialize conda for your shell
C:\Users\Nadun Sameera\anaconda3\Scripts\conda.exe init
```
Then **restart VS Code completely** (close and reopen).

---

### Step 2: Activate Conda Environment in VS Code Terminal
```bash
conda activate medibot
```

You should see `(medibot)` appear at the start of your terminal prompt.

---

### Step 3: Install All Required Packages
With the `medibot` environment activated, run:
```bash
pip install -r requirements.txt
```

This will install:
- langchain==0.3.26
- flask==3.1.1
- sentence-transformers==4.1.0
- pypdf==5.6.1
- python-dotenv==1.1.0
- **langchain-pinecone==0.2.8** ← This is the missing package!
- langchain-openai==0.3.24
- langchain-community==0.3.26

---

### Step 4: Select Kernel in Jupyter Notebook

1. Open `research/trials.ipynb` in VS Code
2. Look at the **top-right corner** of the notebook window
3. Click on **"Select Kernel"** or the current kernel name
4. Choose one of these options:
   - **Python Environments...** → Select `medibot`
   - Or look for: `Python 3.x.x ('medibot')`

---

### Step 5: Verify Setup

Run this in a notebook cell:
```python
import sys
print("Python executable:", sys.executable)
print("\nShould contain: medibot")

# Test the problematic import
try:
    from langchain_pinecone import PineconeVectorStore
    print("\n✅ SUCCESS: langchain_pinecone is installed!")
except ImportError as e:
    print(f"\n❌ ERROR: {e}")
```

---

## Troubleshooting

### Problem: "conda: command not found" in VS Code Terminal

**Solution 1:** Add Conda to PATH manually
1. Open VS Code Settings (Ctrl + ,)
2. Search for: `terminal.integrated.env.windows`
3. Click "Edit in settings.json"
4. Add:
```json
{
    "terminal.integrated.env.windows": {
        "PATH": "C:\\Users\\Nadun Sameera\\anaconda3;C:\\Users\\Nadun Sameera\\anaconda3\\Scripts;${env:PATH}"
    }
}
```

**Solution 2:** Use Anaconda Prompt Integration
1. Open Command Palette (Ctrl + Shift + P)
2. Type: `Terminal: Select Default Profile`
3. Choose: `Command Prompt` or `PowerShell`
4. Then manually run: `C:\Users\Nadun Sameera\anaconda3\Scripts\activate medibot`

---

### Problem: Kernel keeps using wrong Python

**Solution:**
1. In notebook, click kernel name (top-right)
2. Select **"Select Another Kernel..."**
3. Choose **"Python Environments..."**
4. Pick the one showing: `.conda\envs\medibot\python.exe`

---

## Quick Commands Reference

```bash
# Check which Python is being used
where python

# Check which environment is active
conda env list

# Install a specific package
pip install langchain-pinecone==0.2.8

# List installed packages
pip list | findstr langchain

# Reinstall all requirements
pip install -r requirements.txt --force-reinstall
```

---

## Next Steps After Setup

Once setup is complete, go back to your `trials.ipynb` and re-run the cell:
```python
from langchain_pinecone import PineconeVectorStore
vectorstore = PineconeVectorStore(
    index=index,
    embedding=embedding,
    text_key="text"
)
vectorstore.add_documents(texts_chunk)
print("Data successfully stored in Pinecone")
```

This should now work without errors! 🎉
