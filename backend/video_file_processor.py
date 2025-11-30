import cv2
import requests
import argparse
from datetime import datetime
import os
from cv_modules import PlateDetector
from config import settings

class VideoFileProcessor:
    def __init__(self, video_path, api_url="http://localhost:8000", mode="entry"):
        self.video_path = video_path
        self.api_url = api_url
        self.mode = mode
        self.plate_detector = PlateDetector()
        self.processed_plates = {}

    def save_snapshot(self, frame, plate_number):
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.mode}_{plate_number}_{timestamp}.jpg"
        filepath = os.path.join(settings.upload_dir, filename)
        cv2.imwrite(filepath, frame)
        return f"/uploads/{filename}"

    def log_vehicle(self, plate_number, snapshot_url):
        try:
            endpoint = "entry" if self.mode == "entry" else "exit"
            response = requests.post(
                f"{self.api_url}/api/parking/{endpoint}",
                json={
                    "plate_number": plate_number,
                    f"{endpoint}_snapshot_url": snapshot_url
                }
            )
            if response.status_code == 200:
                print(f"✓ Vehicle {endpoint} logged: {plate_number}")
                return True
            else:
                print(f"✗ Failed to log {endpoint}: {response.status_code}")
                return False
        except Exception as e:
            print(f"✗ Error logging vehicle: {e}")
            return False

    def should_process_plate(self, plate_number):
        if plate_number in self.processed_plates:
            return False
        self.processed_plates[plate_number] = True
        return True

    def process(self):
        print(f"Processing video: {self.video_path}")
        print(f"Mode: {self.mode}")
        print(f"API URL: {self.api_url}\n")

        cap = cv2.VideoCapture(self.video_path)

        if not cap.isOpened():
            print("Error: Could not open video file")
            return

        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = int(cap.get(cv2.CAP_PROP_FPS))

        print(f"Total frames: {total_frames}")
        print(f"FPS: {fps}\n")

        frame_count = 0
        detected_count = 0

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame_count += 1

            if frame_count % (fps * 2) == 0:
                result = self.plate_detector.detect_and_read_plate(frame)

                if result:
                    plate_text, bbox = result

                    if self.should_process_plate(plate_text):
                        detected_count += 1
                        print(f"\n🚗 Vehicle detected: {plate_text} (Frame {frame_count})")

                        snapshot_url = self.save_snapshot(frame, plate_text)
                        self.log_vehicle(plate_text, snapshot_url)

            if frame_count % 100 == 0:
                progress = (frame_count / total_frames) * 100
                print(f"Progress: {progress:.1f}% ({frame_count}/{total_frames} frames)")

        cap.release()

        print(f"\n=== Processing Complete ===")
        print(f"Total frames processed: {frame_count}")
        print(f"Vehicles detected: {detected_count}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Process video file for vehicle detection")
    parser.add_argument("video_path", help="Path to video file")
    parser.add_argument("--mode", choices=["entry", "exit"], default="entry",
                       help="Processing mode (entry or exit)")
    parser.add_argument("--api-url", default="http://localhost:8000",
                       help="API URL")

    args = parser.parse_args()

    processor = VideoFileProcessor(args.video_path, args.api_url, args.mode)
    processor.process()
