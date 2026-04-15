# 🔧 SSL Error Fix + Environment Setup

## ⚠️ Problem Detected

Your Anaconda installation has an **OpenSSL/SSL error**. This prevents conda from downloading packages.

**Error:** `OpenSSL appears to be unavailable on this machine`

---

## ✅ Solution: Two Options

### **Option 1: Repair Anaconda (Recommended)**

1. **Open Anaconda Prompt as Administrator**
   - Press `Win + X`
   - Click "Windows Terminal (Admin)" or "Command Prompt (Admin)"

2. **Update conda base environment:**
   ```bash
   conda update -n base conda -y
   conda install -n base openssl -y
   ```

3. **Then recreate medibot environment:**
   ```bash
   conda env remove -n medibot -y
   conda create -n medibot python=3.11 -y
   conda activate medibot
   cd "C:\Users\Nadun Sameera\OneDrive\Desktop\New folder (2)\Chat bot"
   pip install -r requirements.txt
   ```

---

### **Option 2: Reinstall Anaconda (If Option 1 fails)**

1. **Download Anaconda:**
   - Go to: https://www.anaconda.com/download
   - Download the latest Windows installer

2. **Uninstall old Anaconda:**
   - Go to Settings → Apps → Anaconda3 → Uninstall
   - Or run: `C:\ProgramData\anaconda3\Uninstall-Anaconda3.exe`

3. **Install new Anaconda:**
   - Run the downloaded installer
   - Choose "Just Me" installation
   - Check "Add Anaconda to PATH" (optional but helpful)

4. **Create medibot environment:**
   ```bash
   conda create -n medibot python=3.11 -y
   conda activate medibot
   cd "C:\Users\Nadun Sameera\OneDrive\Desktop\New folder (2)\Chat bot"
   pip install -r requirements.txt
   ```

---

### **Option 3: Use pip and venv (No conda needed)**

If you don't want to fix conda, you can use Python's built-in venv:

1. **Open Command Prompt in your project folder:**
   ```bash
   cd "C:\Users\Nadun Sameera\OneDrive\Desktop\New folder (2)\Chat bot"
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv-medibot
   ```

3. **Activate it:**
   ```bash
   venv-medibot\Scripts\activate
   ```

4. **Install packages:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure VS Code:**
   - Open VS Code
   - Press `Ctrl + Shift + P`
   - Type: "Python: Select Interpreter"
   - Choose: `.\venv-medibot\Scripts\python.exe`

---

## 🎯 Quick Fix Commands (Run in Anaconda Prompt as Admin)

```bash
# Fix SSL issue
conda update -n base conda -y
conda install -n base openssl -y

# Remove old environment
conda env remove -n medibot -y

# Create new environment with Python 3.11
conda create -n medibot python=3.11 -y

# Activate environment
conda activate medibot

# Navigate to project
cd "C:\Users\Nadun Sameera\OneDrive\Desktop\New folder (2)\Chat bot"

# Install packages
pip install -r requirements.txt

# Verify installation
python verify_setup.py
```

---

## 📝 After Installing

1. **Restart VS Code completely**

2. **Open `research/trials.ipynb`**

3. **Select kernel:**
   - Click "Select Kernel" (top-right)
   - Choose `Python 3.11.x ('medibot')`

4. **Test the import:**
   ```python
   from langchain_pinecone import PineconeVectorStore
   print("✅ Success!")
   ```

---

## 🆘 Still Having Issues?

### Check if conda works:
```bash
conda --version
conda info
```

### Check Python version:
```bash
python --version
```

### List environments:
```bash
conda env list
```

### If all else fails:
Use **Option 3 (venv)** - it's simpler and doesn't require conda!

---

## 📞 Need More Help?

The SSL error usually means:
- Anaconda installation is corrupted
- OpenSSL is missing from base environment
- Firewall/antivirus blocking conda

**Easiest fix:** Use Option 3 (venv) to avoid conda entirely!
