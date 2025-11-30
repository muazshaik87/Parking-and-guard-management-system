# Troubleshooting Guide

## Common Issues and Solutions

### 1. Connection Refused Error (ERR_CONNECTION_REFUSED)

**Problem:** Frontend cannot connect to backend API at `http://localhost:8000`

**Solution:** Start the backend server

**Steps:**

1. **Open a terminal/command prompt**

2. **Navigate to the backend directory:**
   ```bash
   cd project/backend
   ```

3. **Activate the virtual environment:**
   ```bash
   # On Windows:
   venv\Scripts\activate
   
   # On Linux/Mac:
   source venv/bin/activate
   ```

4. **Start the backend server:**
   ```bash
   python main.py
   ```

5. **Verify it's running:**
   - You should see: `INFO:     Uvicorn running on http://0.0.0.0:8000`
   - Open browser: `http://localhost:8000` - should show API info

6. **Keep this terminal open** - the server must stay running

---

### 2. Video Upload Error: "File type not supported"

**Problem:** MP4 video files are rejected during upload

**Solution:** The backend now accepts all common video formats. If you still get this error:

1. **Check your video file:**
   - Supported formats: `.mp4`, `.avi`, `.mov`, `.wmv`, `.webm`, `.mpeg`, `.mpg`, `.mkv`, `.m4v`
   - File size limit: 500MB

2. **If your video is in a different format:**
   - Convert to MP4 using a tool like:
     - [HandBrake](https://handbrake.fr/) (free)
     - [FFmpeg](https://ffmpeg.org/) (command line)
     - Online converters

3. **If using MP4 and still getting errors:**
   - The video codec might not be supported
   - Convert to MP4 with H.264 codec:
     ```bash
     # Using FFmpeg:
     ffmpeg -i input.mp4 -c:v libx264 -c:a aac output.mp4
     ```

4. **Check backend logs** for specific error messages

---

### 3. Backend Server Won't Start

**Problem:** Error when running `python main.py`

**Solutions:**

1. **Check Python version:**
   ```bash
   python --version
   # Should be 3.9 or higher
   ```

2. **Install dependencies:**
   ```bash
   cd project/backend
   pip install -r requirements.txt
   ```

3. **Check if port 8000 is already in use:**
   ```bash
   # Windows:
   netstat -ano | findstr :8000
   
   # Linux/Mac:
   lsof -i :8000
   ```
   - If something is using port 8000, either:
     - Stop that process, OR
     - Change port in `main.py` (last line): `uvicorn.run("main:app", host="0.0.0.0", port=8001)`
     - Update frontend `src/api.ts`: Change `http://localhost:8000` to `http://localhost:8001`

4. **Check Supabase configuration:**
   - Verify `.env` file exists in `backend/` directory
   - Check that `SUPABASE_URL` and `SUPABASE_KEY` are set (or leave empty for in-memory mode)

---

### 4. Frontend Not Loading Data

**Problem:** Dashboard shows empty or loading forever

**Solutions:**

1. **Check backend is running** (see Issue #1)

2. **Check browser console** (F12) for errors

3. **Verify API endpoint:**
   - Open: `http://localhost:8000/api/stats`
   - Should return JSON data

4. **Check CORS settings** (should be enabled by default)

---

### 5. Video Processing Takes Too Long

**Problem:** Video upload hangs or takes very long

**Solutions:**

1. **Reduce video size:**
   - Use shorter videos for testing (< 1 minute)
   - Compress video before uploading

2. **Check system resources:**
   - Ensure enough RAM (8GB+ recommended)
   - GPU acceleration helps (CUDA)

3. **Check backend logs** for processing progress

---

### 6. No License Plates Detected

**Problem:** Video processes but no plates found

**Solutions:**

1. **Video quality:**
   - Ensure license plates are clearly visible
   - Good lighting conditions
   - Plates should be readable by human eye

2. **Camera angle:**
   - Plates should be facing camera
   - Not too far away
   - Not at extreme angles

3. **Try different video:**
   - Test with a known good video first
   - Check if plates are in standard format

---

## Quick Start Checklist

Before using the system, ensure:

- [ ] Backend server is running (`python main.py` in `backend/` directory)
- [ ] Backend shows: `Uvicorn running on http://0.0.0.0:8000`
- [ ] Frontend is running (`npm run dev` in project root)
- [ ] Browser console shows no connection errors
- [ ] Video file is in supported format (MP4 recommended)
- [ ] Video file size is under 500MB

---

## Getting Help

If issues persist:

1. **Check backend logs** - Look for error messages
2. **Check browser console** (F12) - Look for JavaScript errors
3. **Verify all dependencies are installed:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
4. **Try restarting both frontend and backend**

---

## System Requirements

- **Python:** 3.9 or higher
- **Node.js:** 16.x or higher
- **RAM:** 8GB minimum, 16GB recommended
- **GPU:** Optional but recommended for faster processing
- **Storage:** 50GB+ for models and uploads

---

## Testing the System

1. **Test backend API:**
   ```bash
   curl http://localhost:8000/api/stats
   ```

2. **Test video upload:**
   - Use a short test video (< 30 seconds)
   - Ensure it has visible license plates
   - Upload via dashboard

3. **Check database:**
   - View dashboard for logged vehicles
   - Check `backend/uploads/` for saved snapshots

