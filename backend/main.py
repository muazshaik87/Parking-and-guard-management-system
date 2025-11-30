from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
import os
import shutil
from datetime import datetime, timezone
from typing import Optional, List

from database import db
from models import (
    VehicleEntryRequest,
    VehicleExitRequest,
    GuardActivityRequest,
    AlertRequest,
    ResolveAlertRequest,
    GuardPresenceRequest
)
from config import settings
# Import PlateDetector directly to avoid importing all CV modules at startup
# Avoid importing heavy CV modules at startup; import lazily in endpoints

app = FastAPI(title="Parking & Guard Monitoring System", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs(settings.upload_dir, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=settings.upload_dir), name="uploads")

@app.get("/")
async def root():
    return {
        "message": "Parking & Guard Monitoring System API",
        "version": "1.0.0",
        "endpoints": {
            "vehicles": "/api/vehicles",
            "parking": "/api/parking",
            "guard": "/api/guard",
            "alerts": "/api/alerts"
        }
    }

@app.post("/api/upload-snapshot")
async def upload_snapshot(file: UploadFile = File(...)):
    try:
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_{file.filename}"
        filepath = os.path.join(settings.upload_dir, filename)

        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return {"url": f"/uploads/{filename}", "filename": filename}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/test-detection")
async def test_detection(file: UploadFile = File(...)):
    """Debug endpoint to test plate detection on a single image"""
    try:
        from cv_modules.plate_detector import PlateDetector
        import cv2
        import numpy as np
        
        # Read image
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if frame is None:
            raise HTTPException(status_code=400, detail="Could not decode image")
        
        # Initialize detector
        detector = PlateDetector()
        
        # Detect vehicles
        vehicles = detector.detect_vehicles(frame)
        
        # Try to detect plate
        result = detector.detect_and_read_plate(frame)
        
        return {
            "success": True,
            "vehicles_detected": len(vehicles),
            "plate_detected": result is not None,
            "plate_text": result[0] if result else None,
            "plate_bbox": result[1] if result else None,
            "image_size": {"width": frame.shape[1], "height": frame.shape[0]}
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error testing detection: {str(e)}")


@app.post("/api/process-video")
async def process_video(file: UploadFile = File(...), mode: str = "entry"):
    try:
        # Validate file type
        allowed_mime_types = [
            "video/mp4", "video/x-m4v", "video/quicktime",  # MP4 variants
            "video/avi", "video/x-msvideo",  # AVI
            "video/x-ms-wmv",  # WMV
            "video/webm",  # WebM
            "video/mpeg", "video/mpg",  # MPEG
            "video/x-matroska",  # MKV
            "application/octet-stream"  # Fallback for some browsers
        ]
        
        # Check content type
        content_type = file.content_type or ""
        file_extension = os.path.splitext(file.filename or "")[1].lower() if file.filename else ""
        
        # Allow if MIME type matches or file extension is video format
        is_video = (
            any(mime in content_type for mime in allowed_mime_types) or
            file_extension in [".mp4", ".avi", ".mov", ".wmv", ".webm", ".mpeg", ".mpg", ".mkv", ".m4v"]
        )
        
        if not is_video:
            raise HTTPException(
                status_code=415,
                detail=f"Unsupported file type. Received: {content_type or 'unknown'}. Please upload a video file (MP4, AVI, MOV, WMV, WebM, etc.)"
            )
        
        # Save uploaded video temporarily
        os.makedirs("./temp", exist_ok=True)
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        safe_filename = file.filename.replace(" ", "_") if file.filename else "video"
        temp_video_path = os.path.join("./temp", f"upload_{timestamp}_{safe_filename}")
        
        # Write file in chunks to handle large files
        with open(temp_video_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Initialize detectors (lazy import to avoid startup dependency issues)
        # This can take 20-40 seconds on first load (downloading models)
        from cv_modules.plate_detector import PlateDetector
        detector = PlateDetector()

        import cv2  # local import to avoid import cost when unused
        processed = set()
        detections = []
        handled_with_cv2 = False
        max_detections = 5  # Limit detections to speed up processing
        frame_skip_interval = 1  # Process every 1 second for better detection

        # Try OpenCV first (FFMPEG backend), then fallback to default backend
        cap = cv2.VideoCapture(temp_video_path, cv2.CAP_FFMPEG)
        if not cap.isOpened():
            cap.release()
            cap = cv2.VideoCapture(temp_video_path)
        if cap.isOpened():
            handled_with_cv2 = True
            fps = max(1, int(cap.get(cv2.CAP_PROP_FPS)) or 24)
            frame_count = 0
            frames_to_skip = fps * frame_skip_interval  # Process every 3 seconds
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                frame_count += 1
                # Skip frames to speed up processing
                if frame_count % frames_to_skip != 0:
                    continue
                # Early exit if we've found enough plates
                if len(detections) >= max_detections:
                    break
                try:
                    result = detector.detect_and_read_plate(frame)
                except Exception as e:
                    # Log error but continue processing
                    print(f"Error detecting plate in frame {frame_count}: {str(e)}")
                    result = None
                
                if result:
                    plate_text, bbox = result
                    if plate_text in processed:
                        continue
                    processed.add(plate_text)
                    snapshot_filename = f"{mode}_{plate_text}_{timestamp}.jpg"
                    snapshot_path = os.path.join(settings.upload_dir, snapshot_filename)
                    os.makedirs(settings.upload_dir, exist_ok=True)
                    cv2.imwrite(snapshot_path, frame)
                    snapshot_url = f"/uploads/{snapshot_filename}"
                    if mode == "entry":
                        vehicle = await db.get_or_create_vehicle(plate_text)
                        await db.create_parking_entry(vehicle["id"], plate_text, snapshot_url)
                    else:
                        await db.create_parking_exit(plate_text, snapshot_url)
                    detections.append({"plate_number": plate_text, "snapshot_url": snapshot_url, "bbox": bbox})
            cap.release()

        # If OpenCV failed, fallback to imageio (FFmpeg-backed reader)
        if not handled_with_cv2:
            try:
                import imageio.v2 as iio
                import numpy as np
                reader = iio.get_reader(temp_video_path)
                meta = reader.get_meta_data()
                fps = int(meta.get('fps', 24)) or 24
                frame_skip_interval = 1  # Process every 1 second for better detection
                frames_to_skip = fps * frame_skip_interval
                max_detections = 5  # Limit detections
                for idx, frame in enumerate(reader):
                    if idx % frames_to_skip != 0:
                        continue
                    # Early exit if we've found enough plates
                    if len(detections) >= max_detections:
                        break
                    if not isinstance(frame, np.ndarray):
                        frame = np.asarray(frame)
                    # Ensure BGR for OpenCV routines if detector expects BGR
                    if frame.ndim == 3 and frame.shape[2] == 3:
                        frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                    else:
                        frame_bgr = frame
                    try:
                        result = detector.detect_and_read_plate(frame_bgr)
                    except Exception as e:
                        # Log error but continue processing
                        print(f"Error detecting plate in frame {idx}: {str(e)}")
                        result = None
                    
                    if result:
                        plate_text, bbox = result
                        if plate_text in processed:
                            continue
                        processed.add(plate_text)
                        snapshot_filename = f"{mode}_{plate_text}_{timestamp}.jpg"
                        snapshot_path = os.path.join(settings.upload_dir, snapshot_filename)
                        os.makedirs(settings.upload_dir, exist_ok=True)
                        cv2.imwrite(snapshot_path, frame_bgr)
                        snapshot_url = f"/uploads/{snapshot_filename}"
                        if mode == "entry":
                            vehicle = await db.get_or_create_vehicle(plate_text)
                            await db.create_parking_entry(vehicle["id"], plate_text, snapshot_url)
                        else:
                            await db.create_parking_exit(plate_text, snapshot_url)
                        detections.append({"plate_number": plate_text, "snapshot_url": snapshot_url, "bbox": bbox})
                try:
                    reader.close()
                except Exception:
                    pass
            except ImportError:
                raise HTTPException(status_code=415, detail="Unsupported video format. Install imageio and imageio-ffmpeg for broader codec support.")
        try:
            os.remove(temp_video_path)
        except Exception:
            pass

        return {"success": True, "mode": mode, "detections": detections}
    except HTTPException:
        raise
    except Exception as e:
        error_msg = str(e)
        # Provide more helpful error messages
        if "codec" in error_msg.lower() or "format" in error_msg.lower():
            raise HTTPException(
                status_code=415,
                detail=f"Video codec not supported. Please try converting your video to MP4 (H.264 codec). Original error: {error_msg}"
            )
        raise HTTPException(status_code=500, detail=f"Error processing video: {error_msg}")

@app.post("/api/parking/entry")
async def vehicle_entry(request: VehicleEntryRequest):
    try:
        vehicle = await db.get_or_create_vehicle(request.plate_number)
        session = await db.create_parking_entry(
            vehicle["id"],
            request.plate_number,
            request.entry_snapshot_url
        )
        return {
            "success": True,
            "message": f"Vehicle {request.plate_number} entry logged",
            "session": session
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/parking/exit")
async def vehicle_exit(request: VehicleExitRequest):
    try:
        session = await db.create_parking_exit(
            request.plate_number,
            request.exit_snapshot_url
        )

        if not session:
            raise HTTPException(
                status_code=404,
                detail=f"No active parking session found for {request.plate_number}"
            )

        return {
            "success": True,
            "message": f"Vehicle {request.plate_number} exit logged",
            "session": session,
            "duration_minutes": session["duration_minutes"]
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/parking/current")
async def get_current_vehicles():
    try:
        vehicles = await db.get_vehicles_inside()
        return {
            "success": True,
            "count": len(vehicles),
            "vehicles": vehicles
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/parking/history")
async def get_parking_history(plate_number: Optional[str] = None, limit: int = 100):
    try:
        history = await db.get_parking_history(plate_number, limit)
        return {
            "success": True,
            "count": len(history),
            "history": history
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/guard/activity")
async def log_guard_activity(request: GuardActivityRequest):
    try:
        activity = await db.log_guard_activity(
            request.guard_name,
            request.activity_type,
            request.status,
            request.location,
            request.snapshot_url,
            request.notes
        )
        return {
            "success": True,
            "message": f"Guard activity logged for {request.guard_name}",
            "activity": activity
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/guard/activity")
async def get_guard_activity(guard_name: Optional[str] = None, limit: int = 100):
    try:
        activities = await db.get_guard_activity(guard_name, limit)
        return {
            "success": True,
            "count": len(activities),
            "activities": activities
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/guard/status/{guard_name}")
async def get_guard_status(guard_name: str):
    try:
        latest = await db.get_latest_guard_activity(guard_name)

        if not latest:
            return {
                "success": True,
                "guard_name": guard_name,
                "status": "unknown",
                "last_activity": None
            }

        timestamp = datetime.fromisoformat(latest["timestamp"].replace("Z", "+00:00"))
        minutes_since = round((datetime.now(timezone.utc) - timestamp).total_seconds() / 60)

        status = "active" if minutes_since < settings.guard_inactivity_threshold_minutes else "inactive"

        return {
            "success": True,
            "guard_name": guard_name,
            "status": status,
            "last_activity": latest,
            "minutes_since_activity": minutes_since
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/guard/check-inactivity")
async def check_guard_inactivity():
    try:
        inactive_guards = await db.check_guard_inactivity(settings.guard_inactivity_threshold_minutes)
        return {
            "success": True,
            "count": len(inactive_guards),
            "inactive_guards": inactive_guards
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/alerts")
async def create_alert(request: AlertRequest):
    try:
        alert = await db.create_alert(
            request.alert_type,
            request.severity,
            request.message,
            request.metadata
        )
        return {
            "success": True,
            "message": "Alert created",
            "alert": alert
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/alerts/active")
async def get_active_alerts():
    try:
        alerts = await db.get_active_alerts()
        return {
            "success": True,
            "count": len(alerts),
            "alerts": alerts
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/alerts/resolve")
async def resolve_alert(request: ResolveAlertRequest):
    try:
        alert = await db.resolve_alert(request.alert_id, request.resolved_by)
        return {
            "success": True,
            "message": "Alert resolved",
            "alert": alert
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/stats")
async def get_statistics():
    try:
        current_vehicles = await db.get_vehicles_inside()
        active_alerts = await db.get_active_alerts()
        inactive_guards = await db.check_guard_inactivity(settings.guard_inactivity_threshold_minutes)

        return {
            "success": True,
            "stats": {
                "vehicles_inside": len(current_vehicles),
                "active_alerts": len(active_alerts),
                "inactive_guards": len(inactive_guards),
                "timestamp": datetime.now(timezone.utc).isoformat()
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
