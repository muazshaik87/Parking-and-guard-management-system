# Backend Server Start Guide

## 🚨 If you're getting "Cannot connect to server" error

Follow these steps **in order**:

---

## Step 1: Run Diagnostic Test

First, let's check what's wrong:

```bash
cd project/backend
python test_server.py
```

This will tell you exactly what's missing or broken.

---

## Step 2: Install Dependencies (if needed)

If the diagnostic shows missing packages:

```bash
cd project/backend

# Activate virtual environment
venv\Scripts\activate    # Windows
# OR
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

---

## Step 3: Start the Server

### Option A: Use the startup script (Easiest)

**Windows:**
```bash
cd project/backend
start_server.bat
```

**Linux/Mac:**
```bash
cd project/backend
chmod +x start_server.sh
./start_server.sh
```

### Option B: Manual start

```bash
cd project/backend

# Activate virtual environment
venv\Scripts\activate    # Windows
# OR
source venv/bin/activate  # Linux/Mac

# Start server
python main.py
```

---

## Step 4: Verify Server is Running

**Open in browser:** http://localhost:8000

You should see:
```json
{
  "message": "Parking & Guard Monitoring System API",
  "version": "1.0.0",
  ...
}
```

**If you see this, the server is running! ✅**

---

## Common Problems & Solutions

### Problem 1: "Port 8000 already in use"

**Solution:**
```bash
# Windows - Find what's using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID with the number from above)
taskkill /PID <PID> /F

# Linux/Mac - Find what's using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>
```

**OR** change the port in `main.py` (last line):
```python
uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True)
```

Then update `src/api.ts`:
```typescript
const API_BASE_URL = 'http://localhost:8001/api';
```

---

### Problem 2: "Module not found" errors

**Solution:**
```bash
cd project/backend
venv\Scripts\activate    # Windows
# OR
source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

---

### Problem 3: "Virtual environment not activated"

**Solution:**
Make sure you see `(venv)` in your terminal prompt:
```bash
(venv) C:\Users\...\project\backend>
```

If not, activate it:
```bash
venv\Scripts\activate    # Windows
# OR
source venv/bin/activate  # Linux/Mac
```

---

### Problem 4: Server starts but immediately crashes

**Check the error message:**
- **Database error?** - Check if Supabase is configured (or use in-memory mode)
- **Import error?** - Run `pip install -r requirements.txt`
- **Port error?** - Port 8000 is in use (see Problem 1)

---

### Problem 5: "Python not found"

**Solution:**
- Make sure Python 3.9+ is installed
- Check: `python --version`
- If `python` doesn't work, try `python3`

---

## Quick Checklist

Before starting the server, make sure:

- [ ] You're in the `project/backend` directory
- [ ] Virtual environment is activated (see `(venv)` in prompt)
- [ ] Dependencies are installed (`pip install -r requirements.txt`)
- [ ] Port 8000 is not in use
- [ ] Python 3.9+ is installed

---

## Test if Server is Running

**Method 1: Browser**
- Open: http://localhost:8000
- Should show API info

**Method 2: Command Line**
```bash
# Windows
curl http://localhost:8000

# Linux/Mac
curl http://localhost:8000
```

**Method 3: Check Process**
```bash
# Windows
netstat -ano | findstr :8000

# Linux/Mac
lsof -i :8000
```

---

## Still Not Working?

1. **Run diagnostic:** `python test_server.py`
2. **Check error messages** in the terminal
3. **Verify Python version:** `python --version` (should be 3.9+)
4. **Check if port is free:** See Problem 1 above
5. **Reinstall dependencies:** `pip install -r requirements.txt --force-reinstall`

---

## Expected Output When Server Starts

```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

**If you see this, the server is running correctly! ✅**

---

## Need More Help?

1. Check the error message in the terminal
2. Run `python test_server.py` for diagnostics
3. Check `TROUBLESHOOTING.md` for more solutions

