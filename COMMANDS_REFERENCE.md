# Quick Commands Reference

## ⚠️ Important: Where to Run Commands

**Frontend commands** must be run from `project/frontend/`  
**Backend commands** must be run from `project/backend/`

---

## Frontend Commands

**Location:** `project/frontend/`

```bash
# Navigate to frontend
cd project/frontend

# Install dependencies (first time only)
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Run linter
npm run lint

# Type check
npm run typecheck
```

**❌ Don't run npm commands from `backend/` directory!**

---

## Backend Commands

**Location:** `project/backend/`

```bash
# Navigate to backend
cd project/backend

# Activate virtual environment
venv\Scripts\activate    # Windows
# OR
source venv/bin/activate  # Linux/Mac

# Install dependencies (first time only)
pip install -r requirements.txt

# Start server
python main.py

# Run diagnostic test
python test_server.py

# Run entry monitor
python parking_entry_monitor.py

# Run exit monitor
python parking_exit_monitor.py

# Run guard monitor
python guard_presence_monitor.py
```

**❌ Don't run python commands from `frontend/` directory!**

---

## Common Errors & Solutions

### Error: "Could not read package.json"
**Problem:** Running `npm` command from wrong directory  
**Solution:** Make sure you're in `project/frontend/` directory

```bash
# Wrong:
cd project/backend
npm install  # ❌ Error!

# Correct:
cd project/frontend
npm install  # ✅ Works!
```

### Error: "Module not found"
**Problem:** Running `python` command from wrong directory  
**Solution:** Make sure you're in `project/backend/` directory

```bash
# Wrong:
cd project/frontend
python main.py  # ❌ Error!

# Correct:
cd project/backend
python main.py  # ✅ Works!
```

---

## Quick Start (Both Services)

**Terminal 1 - Backend:**
```bash
cd project/backend
venv\Scripts\activate    # Windows
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd project/frontend
npm run dev
```

---

## Directory Structure Reminder

```
project/
├── frontend/          ← Run npm commands here
│   ├── package.json
│   └── src/
│
└── backend/           ← Run python commands here
    ├── main.py
    └── requirements.txt
```

---

## Summary

- **npm commands** → `project/frontend/`
- **python commands** → `project/backend/`
- **Keep both terminals open** when running the system
- **Backend must start first** before frontend can connect

