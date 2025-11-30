# Automatic Vehicle Recognition & Parking + Guard Monitoring System

A complete end-to-end solution for automated parking management and security guard monitoring using computer vision, machine learning, and real-time web dashboards.

## 📁 Project Structure

```
project/
├── frontend/          # React Frontend Application
│   ├── src/          # React components and source code
│   ├── package.json  # Frontend dependencies
│   └── vite.config.ts # Vite configuration
│
├── backend/          # Python Backend API
│   ├── main.py       # FastAPI application
│   ├── cv_modules/   # Computer vision modules
│   ├── requirements.txt # Python dependencies
│   └── venv/         # Python virtual environment
│
└── docs/             # Documentation
    ├── SETUP_GUIDE.md
    ├── API_DOCUMENTATION.md
    └── DATABASE_SCHEMA.sql
```

## Features

### Vehicle Management
- **Automatic Number Plate Recognition (ANPR)** using YOLOv8 + EasyOCR
- **Entry/Exit Logging** with timestamp tracking
- **Duration Calculation** for parking sessions
- **Real-time Vehicle Tracking** showing current occupancy
- **Historical Reports** with complete session logs
- **Snapshot Storage** for entry and exit images

### Guard Monitoring
- **Presence Detection** using YOLOv8 person detection
- **Activity Logging** (check-ins, acknowledgments, alerts)
- **Inactivity Alerts** with configurable thresholds
- **Location Tracking** for multiple guard posts
- **Real-time Status** updates on dashboard

### Dashboard & Analytics
- **Real-time Statistics** (vehicles inside, alerts, guard status)
- **Interactive Web Dashboard** built with React
- **Historical Analytics** and reporting
- **Alert Management** with resolution tracking
- **Auto-refresh** with configurable intervals

### System Architecture
- **Backend API** - FastAPI (Python)
- **Database** - Supabase PostgreSQL
- **Computer Vision** - YOLOv8, EasyOCR, OpenCV
- **Frontend** - React, TypeScript, Tailwind CSS
- **Real-time Updates** - Polling (10s interval)

## Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- GPU with CUDA support (recommended)
- 2-3 cameras (USB/IP cameras)
- Supabase account (optional - can use in-memory mode)

### Installation

**1. Setup Database (Optional)**
```bash
# Go to Supabase Dashboard > SQL Editor
# Run the SQL from: docs/DATABASE_SCHEMA.sql
```

**2. Install Backend**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**3. Install Frontend**
```bash
cd frontend
npm install
```

### Running the System

**Terminal 1 - Start Backend API:**
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
python main.py
```
API runs at `http://localhost:8000`

**Terminal 2 - Start Dashboard:**
```bash
cd frontend
npm run dev
```
Dashboard runs at `http://localhost:5173`

**Terminal 3 - Start Entry Monitor (Optional):**
```bash
cd backend
python parking_entry_monitor.py
```

**Terminal 4 - Start Exit Monitor (Optional):**
```bash
cd backend
python parking_exit_monitor.py
```

**Terminal 5 - Start Guard Monitor (Optional):**
```bash
cd backend
python guard_presence_monitor.py
```

## Project Structure Details

### Frontend (`frontend/`)
- **React + TypeScript** application
- **Vite** for build tooling
- **Tailwind CSS** for styling
- **Components:**
  - `StatisticsCards.tsx` - Dashboard statistics
  - `CurrentVehicles.tsx` - Vehicles currently inside
  - `ParkingHistory.tsx` - Historical logs
  - `GuardMonitoring.tsx` - Guard activity
  - `AlertsPanel.tsx` - Alert management

### Backend (`backend/`)
- **FastAPI** REST API
- **Computer Vision Modules:**
  - `vehicle_detector.py` - Vehicle detection (YOLOv8)
  - `plate_detector.py` - ANPR (YOLOv8 + EasyOCR)
  - `guard_monitor.py` - Guard presence detection
- **Monitoring Scripts:**
  - `parking_entry_monitor.py` - Entry gate monitor
  - `parking_exit_monitor.py` - Exit gate monitor
  - `guard_presence_monitor.py` - Guard monitoring
  - `video_file_processor.py` - Batch video processing

## API Endpoints

### Vehicle Management
- `POST /api/parking/entry` - Log vehicle entry
- `POST /api/parking/exit` - Log vehicle exit
- `GET /api/parking/current` - Get vehicles inside
- `GET /api/parking/history` - Get parking history

### Guard Monitoring
- `POST /api/guard/activity` - Log guard activity
- `GET /api/guard/activity` - Get activity history
- `GET /api/guard/status/{name}` - Get guard status
- `GET /api/guard/check-inactivity` - Check inactive guards

### Alerts & Stats
- `POST /api/alerts` - Create alert
- `GET /api/alerts/active` - Get active alerts
- `POST /api/alerts/resolve` - Resolve alert
- `GET /api/stats` - Get system statistics

Full API documentation: `docs/API_DOCUMENTATION.md`

## Database Schema

### Tables
- **vehicles** - Vehicle registry with plate numbers
- **parking_sessions** - Entry/exit logs with duration
- **guard_activity** - Guard presence and activity logs
- **system_alerts** - Alert management

### Key Features
- Automatic timestamps with triggers
- Row Level Security (RLS) enabled
- Optimized indexes for performance
- Helper functions for common queries

Schema script: `docs/DATABASE_SCHEMA.sql`

## Computer Vision

### Vehicle Detection
- **Model**: YOLOv8 (nano/small/medium/large variants)
- **Classes**: Cars, trucks, buses, motorcycles
- **Confidence**: Adjustable threshold (default 0.5)

### License Plate Recognition
- **Detection**: Contour-based heuristic detection
- **OCR**: EasyOCR for text extraction
- **Preprocessing**: Grayscale, resize, denoise, binarization
- **Validation**: Regex pattern matching

### Guard Monitoring
- **Detection**: YOLOv8 person detection
- **Tracking**: Presence/absence status
- **Motion Detection**: Optional motion-based validation
- **Alerting**: Configurable inactivity threshold

## Configuration

### Backend (`.env` in `backend/`)
```env
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_anon_key
GUARD_INACTIVITY_THRESHOLD_MINUTES=30
ALERT_CHECK_INTERVAL_SECONDS=60
UPLOAD_DIR=./uploads
```

### Camera Sources
```python
# Webcam
camera_source = 0

# IP Camera (RTSP)
camera_source = "rtsp://username:password@ip:port/stream"

# Video File
camera_source = "path/to/video.mp4"
```

## Documentation

- **Setup Guide**: `docs/SETUP_GUIDE.md`
- **API Docs**: `docs/API_DOCUMENTATION.md`
- **Database Schema**: `docs/DATABASE_SCHEMA.sql`
- **Backend README**: `backend/README.md`
- **Troubleshooting**: `TROUBLESHOOTING.md`
- **Quick Start**: `QUICK_START.md`

## Technology Stack

**Backend:**
- FastAPI (Web framework)
- Supabase (Database)
- YOLOv8 (Object detection)
- EasyOCR (Text recognition)
- OpenCV (Computer vision)
- PyTorch (Deep learning)

**Frontend:**
- React 18 (UI framework)
- TypeScript (Type safety)
- Tailwind CSS (Styling)
- Lucide React (Icons)
- Vite (Build tool)

**Infrastructure:**
- PostgreSQL (Database via Supabase)
- CUDA (GPU acceleration)
- Nginx (Reverse proxy - production)
- Systemd (Process management - production)

## System Requirements

**Minimum:**
- CPU: Intel i5 or equivalent
- RAM: 8GB
- GPU: NVIDIA GTX 1060 (4GB VRAM)
- Storage: 50GB
- OS: Ubuntu 20.04+ / Windows 10+

**Recommended:**
- CPU: Intel i7 or AMD Ryzen 7
- RAM: 16GB
- GPU: NVIDIA RTX 3060 (12GB VRAM)
- Storage: 100GB SSD
- OS: Ubuntu 22.04

**Edge Deployment:**
- NVIDIA Jetson Nano / Xavier
- 4GB+ RAM
- 32GB+ storage

## Troubleshooting

See `TROUBLESHOOTING.md` for common issues and solutions.

Quick fixes:
- **Connection refused**: Start backend server first
- **Module not found**: Install dependencies (`pip install -r requirements.txt` or `npm install`)
- **Port in use**: Change port or kill existing process
- **Slow loading**: See `PERFORMANCE_OPTIMIZATIONS.md`

## License

This project is provided as-is for educational and commercial use.

## Support

For issues and questions:
1. Check documentation in `docs/`
2. Review troubleshooting section
3. Test with sample videos first
4. Verify camera and GPU setup

---

**Ready to deploy?** Follow the setup guide in `docs/SETUP_GUIDE.md`

**Need help?** Check `TROUBLESHOOTING.md` for solutions
