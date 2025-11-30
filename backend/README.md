# Backend - Parking & Guard Monitoring System

This directory contains the Python FastAPI backend and computer vision modules.

**Note:** The frontend is located in the `../frontend/` directory.

## Directory Structure

```
backend/
├── main.py                      # FastAPI application
├── config.py                    # Configuration management
├── database.py                  # Database operations
├── models.py                    # Pydantic models
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables
├── uploads/                     # Uploaded snapshots
├── cv_modules/                  # Computer vision modules
│   ├── __init__.py
│   ├── vehicle_detector.py     # Vehicle detection (YOLOv8)
│   ├── plate_detector.py       # License plate ANPR
│   └── guard_monitor.py        # Guard presence detection
├── parking_entry_monitor.py    # Entry gate monitor script
├── parking_exit_monitor.py     # Exit gate monitor script
├── guard_presence_monitor.py   # Guard monitoring script
└── video_file_processor.py     # Process video files
```

## Quick Start

### 1. Install Dependencies

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

Edit `.env` with your Supabase credentials:

```env
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_anon_key
```

### 3. Start API Server

```bash
python main.py
```

API will be available at `http://localhost:8000`

### 4. Run Monitors

**Entry Gate:**
```bash
python parking_entry_monitor.py
```

**Exit Gate:**
```bash
python parking_exit_monitor.py
```

**Guard Monitor:**
```bash
python guard_presence_monitor.py
```

## API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation (Swagger UI).

See `docs/API_DOCUMENTATION.md` for detailed endpoint information.

## Computer Vision Modules

### VehicleDetector
Detects vehicles in frames using YOLOv8.

```python
from cv_modules import VehicleDetector

detector = VehicleDetector()
detections = detector.detect_vehicles(frame)
```

### PlateDetector
Detects and reads license plates using YOLOv8 + EasyOCR.

```python
from cv_modules import PlateDetector

detector = PlateDetector()
result = detector.detect_and_read_plate(frame)
if result:
    plate_text, bbox = result
```

### GuardMonitor
Monitors guard presence using person detection.

```python
from cv_modules import GuardMonitor

monitor = GuardMonitor()
is_present = monitor.is_guard_present(frame)
```

## Scripts

### parking_entry_monitor.py
Monitors entry gate camera and logs vehicle entries.

**Usage:**
```python
monitor = ParkingEntryMonitor(
    camera_source=0,  # Webcam index or RTSP URL
    api_url="http://localhost:8000"
)
monitor.run()
```

### parking_exit_monitor.py
Monitors exit gate camera and logs vehicle exits.

### guard_presence_monitor.py
Monitors guard camera and logs presence/absence.

**Configuration:**
```python
monitor = GuardPresenceMonitor(
    camera_source=0,
    guard_name="Guard-01",
    location="Main Gate",
    api_url="http://localhost:8000"
)
```

### video_file_processor.py
Processes recorded video files for batch analysis.

**Usage:**
```bash
python video_file_processor.py video.mp4 --mode entry
python video_file_processor.py video.mp4 --mode exit
```

## Camera Configuration

### Webcam
```python
camera_source = 0  # First webcam
camera_source = 1  # Second webcam
```

### IP Camera (RTSP)
```python
camera_source = "rtsp://username:password@192.168.1.100:554/stream"
```

### Video File
```python
camera_source = "path/to/video.mp4"
```

## Model Configuration

### Using Different YOLO Models

```python
# Faster but less accurate
detector = VehicleDetector(model_path="yolov8n.pt")

# Balanced
detector = VehicleDetector(model_path="yolov8m.pt")

# More accurate but slower
detector = VehicleDetector(model_path="yolov8l.pt")
```

## Optimization Tips

1. **Reduce Frame Processing Rate**
   ```python
   if frame_count % 5 == 0:  # Process every 5th frame
       # Process frame
   ```

2. **Lower Camera Resolution**
   ```python
   cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
   cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
   ```

3. **Use GPU Acceleration**
   Ensure CUDA is installed and PyTorch is GPU-enabled:
   ```bash
   pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
   ```

4. **Adjust Confidence Thresholds**
   ```python
   detections = detector.detect_vehicles(frame, conf_threshold=0.7)
   ```

## Troubleshooting

### Camera Not Opening
```bash
# List cameras
ls /dev/video*

# Test camera
ffplay /dev/video0
```

### CUDA Issues
```python
import torch
print(torch.cuda.is_available())  # Should be True
```

### EasyOCR Performance
```python
# Use CPU if GPU causes issues
reader = easyocr.Reader(['en'], gpu=False)
```

## Development

### Adding New Endpoints

1. Define model in `models.py`
2. Add database operation in `database.py`
3. Create endpoint in `main.py`

### Adding New CV Module

1. Create module in `cv_modules/`
2. Import in `cv_modules/__init__.py`
3. Use in monitor scripts

## Testing

```bash
# Test API
curl http://localhost:8000/api/stats

# Test vehicle entry
curl -X POST http://localhost:8000/api/parking/entry \
  -H "Content-Type: application/json" \
  -d '{"plate_number": "TEST123"}'
```
