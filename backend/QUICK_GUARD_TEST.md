# Quick Guard Detection Test

Fastest way to test guard monitoring.

---

## ⚡ Quick Test (3 Steps)

### Step 1: Create Test Video (Optional)

```bash
cd project/backend

# Create a 30-second test video
python create_test_video.py
```

This creates `test_guard_video.mp4` with a simulated person.

### Step 2: Test Detection

```bash
# Test with created video
python test_guard_detection.py test_guard_video.mp4

# OR test with webcam
python test_guard_detection.py

# OR test with your own video
python test_guard_detection.py your_video.mp4
```

### Step 3: Check Results

Watch the video and check console output for:
- ✅ Detection messages
- 📊 Detection rate percentage
- 💡 Interpretation and tips

---

## 🎥 Using Your Own Video

### Option 1: Use Webcam

```bash
python guard_presence_monitor.py --camera 0
```

### Option 2: Use Video File

```bash
python guard_presence_monitor.py --video test_video.mp4
```

### Option 3: Download Sample Video

1. Go to **Pexels.com** → Videos
2. Search: "person walking" or "security guard"
3. Download MP4
4. Test: `python test_guard_detection.py downloaded_video.mp4`

---

## 📊 What to Expect

### Good Results:
- Detection rate: 70-90%
- Person clearly detected
- Smooth detection

### If Detection is Low:
- Lower confidence: Change `conf_threshold=0.2` in code
- Check video quality
- Ensure person is visible

---

## 🎯 Test Commands

```bash
# Create test video
python create_test_video.py

# Test detection
python test_guard_detection.py test_guard_video.mp4

# Run full monitor (with API logging)
python guard_presence_monitor.py --video test_guard_video.mp4
```

---

**That's it!** Start with `create_test_video.py` to generate a test video, then test it! 🚀

