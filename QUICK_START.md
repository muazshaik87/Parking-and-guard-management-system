# Quick Start Guide

## 🚀 Start the System in 3 Steps

### Step 1: Start Backend Server

**Open Terminal 1:**

```bash
cd project/backend
venv\Scripts\activate    # Windows
# OR
source venv/bin/activate  # Linux/Mac

python main.py
```

**Wait for:** `INFO:     Uvicorn running on http://0.0.0.0:8000`

✅ **Keep this terminal open!**

---

### Step 2: Start Frontend Dashboard

**Open Terminal 2:**

```bash
cd project/frontend
npm install  # First time only
npm run dev
```

**Wait for:** `Local: http://localhost:5173`

✅ **Keep this terminal open!**

---

### Step 3: Open Dashboard

Open your browser and go to: **http://localhost:5173**

You should see the dashboard loading data from the backend.

---

## 📹 Upload a Video

1. In the dashboard, find the "Process local video" section
2. Select "Entry" or "Exit" mode
3. Click "Choose File" and select your MP4 video
4. Wait for processing (may take a few seconds)
5. View detected license plates below

---

## ✅ Verify Everything Works

**Test Backend:**
- Open: http://localhost:8000
- Should show API information

**Test API:**
- Open: http://localhost:8000/api/stats
- Should return JSON with statistics

**Test Dashboard:**
- Open: http://localhost:5173
- Should show dashboard with data loading

---

## ⚠️ Common Issues

### "Connection Refused" Error
→ **Backend is not running!** Go back to Step 1.

### "File type not supported"
→ Make sure your video is MP4 format (or other supported format)

### Dashboard shows "Loading..."
→ Check that backend is running and accessible at http://localhost:8000

---

## 📝 Notes

- **Backend must run first** before frontend can work
- **Both terminals must stay open** while using the system
- **Video files** should be under 500MB
- **Supported formats:** MP4, AVI, MOV, WMV, WebM, MPEG, MKV
- **Project Structure:**
  - Frontend code is in `frontend/` directory
  - Backend code is in `backend/` directory

---

## 🆘 Need Help?

See `TROUBLESHOOTING.md` for detailed solutions.

