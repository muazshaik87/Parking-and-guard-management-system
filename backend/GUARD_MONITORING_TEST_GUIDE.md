# Guard Monitoring Test Guide

How to test guard presence detection with sample videos.

---

## 🎥 Sample Video Sources

### Option 1: Use Your Webcam (Easiest)

**Test with live camera feed:**

```bash
cd project/backend
python guard_presence_monitor.py
```

This will:
- Use your webcam (camera 0)
- Detect people in real-time
- Log guard activity
- Create alerts if guard is inactive

### Option 2: Download Sample Videos

#### Free Video Sources:

1. **Pexels Videos** (Free, no attribution required):
   - Go to: https://www.pexels.com/videos/
   - Search: "person walking", "security guard", "office"
   - Download MP4 format
   - Examples:
     - Person walking: https://www.pexels.com/video/person-walking-2491284/
     - Office scene: https://www.pexels.com/video/people-in-office-2491284/

2. **Pixabay Videos** (Free):
   - Go to: https://pixabay.com/videos/
   - Search: "person", "security", "guard"
   - Download MP4 format

3. **YouTube** (Download with permission):
   - Use tools like `yt-dlp` or `youtube-dl`
   - Search for "security guard", "person detection test"
   - Convert to MP4 if needed

4. **Create Your Own**:
   - Record with phone/camera
   - Show a person walking/standing
   - 10-30 seconds is enough for testing

---

## 🧪 Testing Guard Detection

### Method 1: Test with Video File

Create a test script to process a video file:

```python
# test_guard_detection.py
import cv2
from cv_modules.guard_monitor import GuardMonitor

def test_guard_in_video(video_path):
    monitor = GuardMonitor()
    cap = cv2.VideoCapture(video_path)
    
    detections = 0
    total_frames = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        total_frames += 1
        is_present = monitor.is_guard_present(frame, conf_threshold=0.3)
        
        if is_present:
            detections += 1
            print(f"Frame {total_frames}: Guard detected!")
        
        # Show frame with detection
        detections_list = monitor.detect_person(frame, conf_threshold=0.3)
        if detections_list:
            frame = monitor.draw_detections(frame, detections_list)
        
        cv2.imshow('Guard Detection Test', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    
    print(f"\nResults:")
    print(f"Total frames: {total_frames}")
    print(f"Detections: {detections}")
    print(f"Detection rate: {detections/total_frames*100:.1f}%")

if __name__ == "__main__":
    test_guard_in_video("test_video.mp4")
```

### Method 2: Use the Guard Monitor Script

The existing `guard_presence_monitor.py` can be modified to use a video file:

```python
# Modify guard_presence_monitor.py to accept video file
python guard_presence_monitor.py --video test_video.mp4
```

---

## 📋 Quick Test Checklist

### What to Test:

1. **Person Detection**:
   - ✅ Person visible → Should detect
   - ✅ Person partially visible → May detect
   - ✅ No person → Should not detect

2. **Guard Activity Logging**:
   - ✅ Detection → Activity logged
   - ✅ No detection → Inactive status
   - ✅ Alert created after threshold

3. **Alert System**:
   - ✅ Guard inactive 30+ minutes → Alert created
   - ✅ Alert appears in dashboard
   - ✅ Alert can be resolved

---

## 🎬 Creating Test Videos

### Simple Test Video (Using Your Phone):

1. **Record 30 seconds** of:
   - Person walking into frame
   - Person standing still
   - Person walking out
   - Empty frame (no person)

2. **Save as MP4** format

3. **Upload to system** or use in test script

### Using OpenCV to Create Test Video:

```python
# create_test_video.py
import cv2
import numpy as np

# Create a simple test video with a moving rectangle (simulating person)
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('test_guard.mp4', fourcc, 20.0, (640, 480))

for i in range(600):  # 30 seconds at 20 fps
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    
    # Simulate person moving
    if 100 < i < 500:
        x = 100 + (i - 100) * 2
        cv2.rectangle(frame, (x, 200), (x+100, 400), (255, 255, 255), -1)
        cv2.putText(frame, 'Person', (x, 190), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    out.write(frame)

out.release()
print("Test video created: test_guard.mp4")
```

---

## 🔍 Testing with API

### Test Guard Activity Endpoint:

```bash
# Log guard activity manually
curl -X POST http://localhost:8000/api/guard/activity \
  -H "Content-Type: application/json" \
  -d '{
    "guard_name": "Guard-01",
    "activity_type": "check_in",
    "status": "active",
    "location": "Main Gate"
  }'

# Check guard status
curl http://localhost:8000/api/guard/status/Guard-01

# Check for inactive guards
curl http://localhost:8000/api/guard/check-inactivity
```

---

## 💡 Recommended Test Videos

### Good Test Videos Should Have:

1. **Clear person visibility**
   - Full body or upper body visible
   - Good lighting
   - Person facing camera (front/side)

2. **Variety of scenarios**:
   - Person standing still
   - Person walking
   - Person sitting
   - Multiple people (optional)

3. **Duration**:
   - 10-60 seconds is sufficient
   - Longer videos for testing inactivity alerts

### Video Specifications:

- **Format**: MP4 (H.264 codec recommended)
- **Resolution**: 640x480 or higher
- **Frame rate**: 15-30 FPS
- **Duration**: 10-60 seconds for quick tests

---

## 🚀 Quick Start Testing

### Step 1: Get a Test Video

**Option A - Use Webcam:**
```bash
cd project/backend
python guard_presence_monitor.py
```

**Option B - Download Sample:**
- Go to Pexels.com
- Search "person walking"
- Download MP4

**Option C - Record Your Own:**
- Use phone camera
- Record 30 seconds of person walking/standing
- Transfer to computer

### Step 2: Test Detection

```bash
# Create test script (see above)
python test_guard_detection.py
```

### Step 3: Check Results

- Watch the video playback
- Check console for detection messages
- Verify detections are logged

---

## 📊 Expected Results

### Good Detection:
- **Detection rate**: 70-90% of frames with person
- **False positives**: < 10%
- **Confidence**: > 0.5 for clear detections

### If Detection is Poor:

1. **Lower confidence threshold**:
   ```python
   is_present = monitor.is_guard_present(frame, conf_threshold=0.2)
   ```

2. **Check video quality**:
   - Ensure person is clearly visible
   - Good lighting
   - Not too far from camera

3. **Adjust camera angle**:
   - Front/side view works best
   - Avoid extreme angles

---

## 🎯 Sample Test Scenarios

### Scenario 1: Guard Present
- **Video**: Person standing/walking in frame
- **Expected**: Detections logged, status = "active"
- **Duration**: 30 seconds

### Scenario 2: Guard Absent
- **Video**: Empty frame (no person)
- **Expected**: No detections, status = "inactive"
- **Duration**: 30 seconds

### Scenario 3: Guard Inactivity Alert
- **Video**: No person for 30+ minutes (or simulate with timestamps)
- **Expected**: Alert created, shown in dashboard
- **Duration**: Simulate with time manipulation

---

## 🛠️ Troubleshooting

### Problem: No detections

**Solutions**:
1. Lower confidence threshold (0.2-0.3)
2. Check video quality (resolution, lighting)
3. Ensure person is clearly visible
4. Try different video angles

### Problem: Too many false positives

**Solutions**:
1. Increase confidence threshold (0.5-0.7)
2. Improve video quality
3. Filter by person size/position

### Problem: Detection too slow

**Solutions**:
1. Reduce video resolution
2. Process every Nth frame (skip frames)
3. Use GPU if available

---

## 📝 Summary

**To test guard monitoring:**

1. ✅ Get a test video (webcam, download, or record)
2. ✅ Run guard monitor script or test script
3. ✅ Check detections in console/logs
4. ✅ Verify alerts in dashboard
5. ✅ Test with different scenarios

**Best test videos:**
- Clear person visibility
- Good lighting
- 10-60 seconds duration
- MP4 format

---

**Ready to test?** Start with your webcam or download a sample video from Pexels!

