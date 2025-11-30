# Fix: ModuleNotFoundError: No module named 'fastapi'

## Problem

You're getting this error:
```
ModuleNotFoundError: No module named 'fastapi'
```

## Cause

The virtual environment is **not activated**, so Python can't find the installed packages.

---

## ✅ Solution

### Step 1: Navigate to Backend Directory

```bash
cd project\backend
```

### Step 2: Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

**You should see `(venv)` in your terminal prompt:**
```
(venv) C:\Users\...\project\backend>
```

### Step 3: Verify FastAPI is Installed

```bash
python -c "import fastapi; print('FastAPI installed')"
```

If you see "FastAPI installed", you're good!

### Step 4: Start the Server

```bash
python main.py
```

---

## 🚀 Quick Fix (Easiest Method)

### Windows: Double-click the script
**Double-click:** `project\backend\START_BACKEND.bat`

This script will:
- ✅ Activate virtual environment automatically
- ✅ Install dependencies if needed
- ✅ Start the server

### Linux/Mac: Run the script
```bash
cd project/backend
chmod +x START_BACKEND.sh
./START_BACKEND.sh
```

---

## ⚠️ Common Mistakes

### Mistake 1: Not activating venv
```bash
cd project\backend
python main.py  # ❌ ERROR: ModuleNotFoundError
```

**Fix:**
```bash
cd project\backend
venv\Scripts\activate  # ✅ Activate first!
python main.py
```

### Mistake 2: Using system Python instead of venv Python
```bash
# Wrong - using system Python
python main.py  # ❌ Can't find fastapi

# Correct - activate venv first
venv\Scripts\activate
python main.py  # ✅ Works!
```

### Mistake 3: Dependencies not installed
```bash
# If fastapi is not installed, install it:
venv\Scripts\activate
pip install -r requirements.txt
```

---

## 🔍 How to Check if Venv is Active

**Look for `(venv)` in your terminal:**
```bash
# Not activated:
C:\Users\...\project\backend>

# Activated (correct):
(venv) C:\Users\...\project\backend>
```

---

## 📝 Step-by-Step (Manual)

1. **Open terminal/command prompt**

2. **Navigate to backend:**
   ```bash
   cd project\backend
   ```

3. **Activate virtual environment:**
   ```bash
   venv\Scripts\activate    # Windows
   # OR
   source venv/bin/activate  # Linux/Mac
   ```

4. **Verify activation:**
   - You should see `(venv)` in prompt
   - If not, repeat step 3

5. **Check FastAPI:**
   ```bash
   python -c "import fastapi"
   ```
   - If no error, proceed
   - If error, run: `pip install -r requirements.txt`

6. **Start server:**
   ```bash
   python main.py
   ```

---

## ✅ Verification

After starting, you should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Test it:** Open `http://localhost:8000` in browser

---

## 🆘 Still Having Issues?

1. **Check Python version:**
   ```bash
   python --version
   # Should be 3.9+
   ```

2. **Reinstall dependencies:**
   ```bash
   venv\Scripts\activate
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. **Recreate virtual environment:**
   ```bash
   cd project\backend
   rmdir /s venv          # Windows
   # OR
   rm -rf venv            # Linux/Mac
   
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

---

## Summary

**The key is:** Always activate the virtual environment before running Python!

```bash
venv\Scripts\activate    # Do this first!
python main.py           # Then run this
```

