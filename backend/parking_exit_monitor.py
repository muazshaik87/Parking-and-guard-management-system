import cv2
import requests
from datetime import datetime
import os
from cv_modules import PlateDetector
from config import settings

class ParkingExitMonitor:
    def __init__(self, camera_source=1, api_url="http://localhost:8000"):
        self.camera_source = camera_source
        self.api_url = api_url
        self.plate_detector = PlateDetector()
        self.processed_plates = {}

    def save_snapshot(self, frame, plate_number):
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        filename = f"exit_{plate_number}_{timestamp}.jpg"
        filepath = os.path.join(settings.upload_dir, filename)
        cv2.imwrite(filepath, frame)
        return f"/uploads/{filename}"

    def log_vehicle_exit(self, plate_number, snapshot_url):
        try:
            response = requests.post(
                f"{self.api_url}/api/parking/exit",
                json={
                    "plate_number": plate_number,
                    "exit_snapshot_url": snapshot_url
                }
            )
            if response.status_code == 200:
                data = response.json()
                duration = data.get('duration_minutes', 0)
                print(f"✓ Vehicle exit logged: {plate_number} (Duration: {duration} minutes)")
                return True
            else:
                print(f"✗ Failed to log exit: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            print(f"✗ Error logging exit: {e}")
            return False

    def should_process_plate(self, plate_number):
        current_time = datetime.utcnow()
        if plate_number in self.processed_plates:
            last_time = self.processed_plates[plate_number]
            time_diff = (current_time - last_time).total_seconds()
            if time_diff < 300:
                return False

        self.processed_plates[plate_number] = current_time
        return True

    def run(self):
        print("Starting Parking Exit Monitor...")
        print(f"Camera source: {self.camera_source}")
        print(f"API URL: {self.api_url}")

        cap = cv2.VideoCapture(self.camera_source)

        if not cap.isOpened():
            print("Error: Could not open camera")
            return

        print("\n=== Monitoring Exit Gate ===")
        print("Press 'q' to quit\n")

        frame_count = 0
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame")
                break

            frame_count += 1

            if frame_count % 5 == 0:
                result = self.plate_detector.detect_and_read_plate(frame)

                if result:
                    plate_text, bbox = result

                    if self.should_process_plate(plate_text):
                        print(f"\n🚗 Vehicle exiting: {plate_text}")

                        snapshot_url = self.save_snapshot(frame, plate_text)

                        self.log_vehicle_exit(plate_text, snapshot_url)

                    frame = self.plate_detector.draw_plate_box(frame, bbox, plate_text)

            cv2.putText(frame, "EXIT GATE", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            cv2.imshow('Exit Gate Monitor', frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()
        print("\nMonitor stopped")

if __name__ == "__main__":
    monitor = ParkingExitMonitor(camera_source=1)
    monitor.run()
