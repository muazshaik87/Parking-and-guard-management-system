# Automatic Vehicle Recognition & Parking + Guard Monitoring System
## Complete Setup Guide

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        CAMERA LAYER                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ Entry Camera │  │ Exit Camera  │  │ Guard Camera │         │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘         │
└─────────┼──────────────────┼──────────────────┼────────────────┘
          │                  │                  │
          ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                     COMPUTER VISION LAYER                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   YOLOv8     │  │   YOLOv8     │  │   YOLOv8     │         │
│  │  + EasyOCR   │  │  + EasyOCR   │  │   Person     │         │
│  │   (ANPR)     │  │   (ANPR)     │  │  Detection   │         │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘         │
└─────────┼──────────────────┼──────────────────┼────────────────┘
          │                  │                  │
          ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                      BACKEND API (FastAPI)                       │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  REST API Endpoints                                       │  │
│  │  • Vehicle Entry/Exit                                     │  │
│  │  • Guard Activity Logging                                 │  │
│  │  • Alert Management                                       │  │
│  │  • Statistics & Reports                                   │  │
│  └──────────────────────────────────────────────────────────┘  │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DATABASE (Supabase PostgreSQL)                │
│                                                                  │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐            │
│  │  vehicles   │  │  parking_   │  │   guard_    │            │
│  │             │  │  sessions   │  │  activity   │            │
│  └─────────────┘  └─────────────┘  └─────────────┘            │
│                                                                  │
│  ┌─────────────┐                                                │
│  │   system_   │                                                │
│  │   alerts    │                                                │
│  └─────────────┘                                                │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                   FRONTEND (React Dashboard)                     │
│                                                                  │
│  • Real-time vehicle monitoring                                 │
│  • Guard activity tracking                                      │
│  • Alert management                                             │
│  • Historical reports                                           │
└─────────────────────────────────────────────────────────────────┘
```

---

## Prerequisites

### Hardware Requirements
- **Computer with GPU** (NVIDIA recommended for YOLOv8 and EasyOCR)
  - Minimum: NVIDIA GTX 1060 or equivalent
  - Recommended: NVIDIA RTX 3060 or higher
  - Alternative: NVIDIA Jetson Nano/Xavier for edge deployment
- **Cameras**: 2-3 USB/IP cameras
  - 1x Entry gate camera
  - 1x Exit gate camera
  - 1x Guard monitoring camera (optional)
- **RAM**: Minimum 8GB, Recommended 16GB
- **Storage**: 50GB+ for models and snapshots

### Software Requirements
- **Python**: 3.9 or higher
- **Node.js**: 16.x or higher
- **npm**: 8.x or higher
- **CUDA Toolkit**: 11.8 or higher (for GPU acceleration)
- **Git**: For version control

---

## Installation Steps

### 1. Clone/Setup Project

```bash
cd project
```

### 2. Database Setup

#### 2.1 Access Supabase Dashboard
The database is already configured with your Supabase credentials.

#### 2.2 Run Database Migration
1. Go to your Supabase dashboard
2. Navigate to SQL Editor
3. Copy the contents of `docs/DATABASE_SCHEMA.sql`
4. Execute the SQL script

This will create:
- `vehicles` table
- `parking_sessions` table
- `guard_activity` table
- `system_alerts` table
- Indexes for performance
- RLS policies for security
- Helper functions

### 3. Backend Setup

#### 3.1 Create Python Virtual Environment

```bash
cd backend
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

#### 3.2 Install Python Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- FastAPI (Web framework)
- Supabase client
- OpenCV (Computer vision)
- Ultralytics YOLOv8 (Object detection)
- EasyOCR (License plate reading)
- And other dependencies

#### 3.3 Download YOLO Models

YOLOv8 models will be automatically downloaded on first run. For better performance, download specific models:

```bash
# In Python
from ultralytics import YOLO

# Download models
YOLO('yolov8n.pt')  # Nano (fastest, least accurate)
YOLO('yolov8s.pt')  # Small
YOLO('yolov8m.pt')  # Medium (recommended)
YOLO('yolov8l.pt')  # Large (best accuracy)
```

#### 3.4 Configure Environment

The `.env` file is already configured. Verify it contains:

```env
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_anon_key
GUARD_INACTIVITY_THRESHOLD_MINUTES=30
ALERT_CHECK_INTERVAL_SECONDS=60
UPLOAD_DIR=./uploads
```

### 4. Frontend Setup

#### 4.1 Install Node Dependencies

```bash
# From project root
npm install
```

#### 4.2 Configure API Endpoint

Edit `src/api.ts` if your backend runs on a different port:

```typescript
const API_BASE_URL = 'http://localhost:8000/api';
```

---

## Running the System

### Step 1: Start the Backend API

```bash
cd backend
source venv/bin/activate  # Or venv\Scripts\activate on Windows
python main.py
```

The API will start at `http://localhost:8000`

### Step 2: Start the Frontend Dashboard

```bash
# From project root
npm run dev
```

The dashboard will start at `http://localhost:5173`

### Step 3: Start Computer Vision Monitors

#### Option A: Entry Gate Monitor
```bash
cd backend
python parking_entry_monitor.py
```

#### Option B: Exit Gate Monitor
```bash
cd backend
python parking_exit_monitor.py
```

#### Option C: Guard Presence Monitor
```bash
cd backend
python guard_presence_monitor.py
```

#### Option D: Process Video File
```bash
cd backend
python video_file_processor.py path/to/video.mp4 --mode entry
```

---

## Camera Configuration

### Camera Sources

The monitors accept camera sources as:
- **Webcam**: `0`, `1`, `2` (device index)
- **IP Camera**: `rtsp://username:password@ip:port/stream`
- **Video File**: `path/to/video.mp4`

### Example: IP Camera

```python
# In parking_entry_monitor.py
monitor = ParkingEntryMonitor(
    camera_source="rtsp://admin:password@192.168.1.100:554/stream",
    api_url="http://localhost:8000"
)
```

### Multiple Camera Setup

Run each monitor in a separate terminal:

**Terminal 1 - Entry Gate:**
```bash
python parking_entry_monitor.py
```

**Terminal 2 - Exit Gate:**
```bash
python parking_exit_monitor.py
```

**Terminal 3 - Guard Monitor:**
```bash
python guard_presence_monitor.py
```

---

## System Usage

### Dashboard Features

1. **Statistics Cards**
   - Vehicles currently inside
   - Active alerts count
   - Inactive guards count

2. **Current Vehicles Panel**
   - Real-time list of vehicles in parking lot
   - Entry time and duration

3. **Guard Monitoring Panel**
   - Recent guard activity
   - Presence status
   - Location tracking

4. **Alerts Panel**
   - Active system alerts
   - Guard inactivity warnings
   - Resolve functionality

5. **Parking History**
   - Complete session logs
   - Entry/exit times
   - Duration calculations

### API Endpoints

#### Vehicle Management
- `POST /api/parking/entry` - Log vehicle entry
- `POST /api/parking/exit` - Log vehicle exit
- `GET /api/parking/current` - Get vehicles inside
- `GET /api/parking/history` - Get parking history

#### Guard Monitoring
- `POST /api/guard/activity` - Log guard activity
- `GET /api/guard/activity` - Get activity history
- `GET /api/guard/status/{name}` - Get guard status
- `GET /api/guard/check-inactivity` - Check inactive guards

#### Alerts
- `POST /api/alerts` - Create alert
- `GET /api/alerts/active` - Get active alerts
- `POST /api/alerts/resolve` - Resolve alert

#### Statistics
- `GET /api/stats` - Get system statistics

---

## Optimization & Fine-Tuning

### 1. License Plate Detection Accuracy

#### Improve OCR Accuracy
```python
# In plate_detector.py, adjust preprocessing
def preprocess_plate(self, plate_image):
    gray = cv2.cvtColor(plate_image, cv2.COLOR_BGR2GRAY)
    # Increase resize factor for better OCR
    resized = cv2.resize(gray, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    # Apply adaptive threshold
    binary = cv2.adaptiveThreshold(resized, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY, 11, 2)
    return binary
```

#### Train Custom YOLO Model
For better plate detection, train YOLOv8 on your specific license plate dataset:

```bash
# Prepare dataset in YOLO format
# Train model
yolo task=detect mode=train model=yolov8n.pt data=plates.yaml epochs=100
```

### 2. Night-Time Performance

```python
# Add preprocessing for low-light conditions
def enhance_low_light(frame):
    lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    l = clahe.apply(l)
    enhanced = cv2.merge([l, a, b])
    return cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
```

### 3. Reduce False Positives

```python
# Add confidence thresholds
MIN_PLATE_CONFIDENCE = 0.7
MIN_PLATE_LENGTH = 6
MAX_PLATE_LENGTH = 10

# Validate plate format
import re
PLATE_PATTERN = r'^[A-Z0-9]{6,10}$'

def validate_plate(text):
    return re.match(PLATE_PATTERN, text) is not None
```

### 4. Performance Optimization

```python
# Process every N frames
SKIP_FRAMES = 5

if frame_count % SKIP_FRAMES == 0:
    # Process frame
    pass
```

---

## Dataset Collection

### Collecting Training Data

1. **Record Video**
   ```bash
   # Record from camera
   ffmpeg -i /dev/video0 -t 300 training_video.mp4
   ```

2. **Extract Frames**
   ```python
   import cv2

   cap = cv2.VideoCapture('training_video.mp4')
   frame_count = 0

   while cap.isOpened():
       ret, frame = cap.read()
       if not ret:
           break

       if frame_count % 30 == 0:  # Every 30 frames
           cv2.imwrite(f'frames/frame_{frame_count}.jpg', frame)

       frame_count += 1
   ```

3. **Annotate Data**
   Use tools like [LabelImg](https://github.com/heartexlabs/labelImg) or [CVAT](https://www.cvat.ai/)

4. **Train Model**
   ```bash
   yolo task=detect mode=train model=yolov8n.pt data=dataset.yaml epochs=100
   ```

---

## Troubleshooting

### Issue: Camera Not Opening

**Solution:**
```bash
# List available cameras
ls /dev/video*

# Test camera
ffplay /dev/video0

# In code, try different indices
camera_source = 0  # Try 0, 1, 2, etc.
```

### Issue: CUDA Out of Memory

**Solution:**
```python
# Use smaller YOLO model
model = YOLO('yolov8n.pt')  # Instead of yolov8l.pt

# Reduce image size
frame = cv2.resize(frame, (640, 480))
```

### Issue: Poor OCR Accuracy

**Solution:**
1. Improve lighting conditions
2. Increase image preprocessing
3. Use multiple OCR engines
4. Train custom model on your plate format

### Issue: API Connection Failed

**Solution:**
```bash
# Check if backend is running
curl http://localhost:8000

# Check firewall settings
sudo ufw allow 8000

# Verify .env configuration
cat backend/.env
```

---

## Deployment

### Production Deployment

1. **Use Production-Grade Server**
   ```bash
   pip install gunicorn
   gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
   ```

2. **Setup Reverse Proxy (Nginx)**
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;

       location /api {
           proxy_pass http://localhost:8000;
       }

       location / {
           proxy_pass http://localhost:5173;
       }
   }
   ```

3. **Enable HTTPS**
   ```bash
   sudo certbot --nginx -d your-domain.com
   ```

4. **Setup Systemd Services**
   ```bash
   # /etc/systemd/system/parking-api.service
   [Unit]
   Description=Parking API

   [Service]
   WorkingDirectory=/path/to/backend
   ExecStart=/path/to/venv/bin/gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```

---

## Next Steps

1. ✅ Database configured
2. ✅ Backend API running
3. ✅ Frontend dashboard running
4. ✅ CV monitors operational
5. 🔄 Collect training data for your specific use case
6. 🔄 Fine-tune models
7. 🔄 Deploy to production

---

## Support & Resources

- **YOLOv8 Documentation**: https://docs.ultralytics.com/
- **EasyOCR GitHub**: https://github.com/JaidedAI/EasyOCR
- **FastAPI Documentation**: https://fastapi.tiangolo.com/
- **Supabase Documentation**: https://supabase.com/docs

---

## License

This system is provided as-is for educational and commercial use.
