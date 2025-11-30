# How to Run Frontend and Backend Separately

## ⚠️ Important: Different Technologies

- **Backend** = Python (FastAPI) → Uses `python main.py`
- **Frontend** = Node.js (React) → Uses `npm run dev`

You **cannot** run the backend with `npm run dev` because it's Python, not Node.js!

---

## ✅ Correct Way to Run

### Backend (Python)

**Location:** `project/backend/`

```bash
cd project/backend

# Activate virtual environment
venv\Scripts\activate    # Windows
# OR
source venv/bin/activate  # Linux/Mac

# Run backend server
python main.py
```

**Result:** Backend runs on `http://localhost:8000`

---

### Frontend (Node.js)

**Location:** `project/frontend/`

```bash
cd project/frontend

# Install dependencies (first time only)
npm install

# Run frontend server
npm run dev
```

**Result:** Frontend runs on `http://localhost:5173`

---

## 🔄 Running Both Separately

### Terminal 1 - Backend (Python)
```bash
cd project/backend
venv\Scripts\activate    # Windows
python main.py
```

### Terminal 2 - Frontend (Node.js)
```bash
cd project/frontend
npm run dev
```

**Both run independently!** ✅

---

## ❌ Common Mistakes

### Mistake 1: Running npm in backend directory
```bash
cd project/backend
npm run dev  # ❌ ERROR: No package.json here!
```

**Error:** `Could not read package.json`  
**Why:** Backend is Python, not Node.js

### Mistake 2: Running python in frontend directory
```bash
cd project/frontend
python main.py  # ❌ ERROR: No main.py here!
```

**Why:** Frontend is Node.js, not Python

---

## ✅ Quick Reference

| Component | Technology | Command | Directory |
|-----------|-----------|---------|-----------|
| **Backend** | Python | `python main.py` | `project/backend/` |
| **Frontend** | Node.js | `npm run dev` | `project/frontend/` |

---

## 🎯 Summary

- **Backend** = Python → `python main.py` (from `backend/`)
- **Frontend** = Node.js → `npm run dev` (from `frontend/`)
- **They run separately** in different terminals
- **They communicate** via HTTP API (`http://localhost:8000`)

---

## 🚀 Quick Start

**Terminal 1:**
```bash
cd project/backend
venv\Scripts\activate
python main.py
```

**Terminal 2:**
```bash
cd project/frontend
npm run dev
```

**That's it!** Both run independently. ✅

