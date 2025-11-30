import cv2
import requests
from datetime import datetime
import time
from cv_modules import GuardMonitor
from config import settings

class GuardPresenceMonitor:
    def __init__(self, camera_source=0, guard_name="Guard-01", location="Main Gate", api_url="http://localhost:8000", video_file=None):
        self.camera_source = camera_source
        self.video_file = video_file
        self.guard_name = guard_name
        self.location = location
        self.api_url = api_url
        self.guard_monitor = GuardMonitor()
        self.last_activity_log = None
        self.last_alert_time = None
        self.check_interval = 60

    def log_guard_activity(self, activity_type, status, notes=None):
        try:
            response = requests.post(
                f"{self.api_url}/api/guard/activity",
                json={
                    "guard_name": self.guard_name,
                    "activity_type": activity_type,
                    "status": status,
                    "location": self.location,
                    "notes": notes
                }
            )
            if response.status_code == 200:
                print(f"✓ Guard activity logged: {status}")
                return True
            return False
        except Exception as e:
            print(f"✗ Error logging activity: {e}")
            return False

    def create_alert(self, message, severity="high"):
        try:
            response = requests.post(
                f"{self.api_url}/api/alerts",
                json={
                    "alert_type": "guard_inactive",
                    "severity": severity,
                    "message": message,
                    "metadata": {
                        "guard_name": self.guard_name,
                        "location": self.location
                    }
                }
            )
            if response.status_code == 200:
                print(f"⚠ Alert created: {message}")
                return True
            return False
        except Exception as e:
            print(f"✗ Error creating alert: {e}")
            return False

    def run(self):
        print(f"Starting Guard Presence Monitor for {self.guard_name}...")
        if self.video_file:
            print(f"Video file: {self.video_file}")
        else:
            print(f"Camera source: {self.camera_source}")
        print(f"Location: {self.location}")
        print(f"API URL: {self.api_url}")

        # Use video file if provided, otherwise use camera
        cap = cv2.VideoCapture(self.video_file if self.video_file else self.camera_source)

        if not cap.isOpened():
            print("Error: Could not open camera")
            return

        print("\n=== Monitoring Guard Presence ===")
        print("Press 'q' to quit\n")

        self.log_guard_activity("check_in", "active", "Monitor started")

        frame_count = 0
        last_check = time.time()

        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame")
                break

            frame_count += 1

            if frame_count % 10 == 0:
                is_present = self.guard_monitor.is_guard_present(frame, conf_threshold=0.5)

                current_time = time.time()
                if current_time - last_check >= self.check_interval:
                    if is_present:
                        self.log_guard_activity("presence_detected", "active")
                        print(f"✓ {self.guard_name} is present")
                    else:
                        self.log_guard_activity("presence_detected", "inactive", "No presence detected")
                        print(f"⚠ {self.guard_name} not detected")

                        if self.last_alert_time is None or (current_time - self.last_alert_time) > 300:
                            self.create_alert(
                                f"{self.guard_name} inactive at {self.location}",
                                severity="high"
                            )
                            self.last_alert_time = current_time

                    last_check = current_time

                detections = self.guard_monitor.detect_person(frame)
                if detections:
                    frame = self.guard_monitor.draw_detections(frame, detections)

            status_text = "PRESENT" if self.guard_monitor.is_guard_present(frame, conf_threshold=0.5) else "ABSENT"
            status_color = (0, 255, 0) if status_text == "PRESENT" else (0, 0, 255)

            cv2.putText(frame, f"Guard: {status_text}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, status_color, 2)
            cv2.putText(frame, f"{self.location}", (10, 70),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

            cv2.imshow('Guard Presence Monitor', frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        self.log_guard_activity("check_in", "inactive", "Monitor stopped")

        cap.release()
        cv2.destroyAllWindows()
        print("\nMonitor stopped")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Guard Presence Monitor")
    parser.add_argument("--camera", "-c", type=int, default=0, help="Camera source number (default: 0)")
    parser.add_argument("--video", "-v", type=str, help="Video file path (overrides camera)")
    parser.add_argument("--guard", "-g", type=str, default="Guard-01", help="Guard name")
    parser.add_argument("--location", "-l", type=str, default="Main Gate", help="Location")
    parser.add_argument("--api", "-a", type=str, default="http://localhost:8000", help="API URL")
    
    args = parser.parse_args()
    
    monitor = GuardPresenceMonitor(
        camera_source=args.camera,
        video_file=args.video,
        guard_name=args.guard,
        location=args.location,
        api_url=args.api
    )
    monitor.run()
