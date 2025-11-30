import cv2
import numpy as np
from ultralytics import YOLO
from typing import List, Tuple, Optional
from datetime import datetime

class GuardMonitor:
    def __init__(self, model_path: str = "yolov8n.pt"):
        self.model = YOLO(model_path)
        self.person_class = 0
        self.last_detection_time = None

    def detect_person(self, frame: np.ndarray, conf_threshold: float = 0.5) -> List[Tuple[int, int, int, int, float]]:
        results = self.model(frame, conf=conf_threshold, verbose=False)

        detections = []
        for result in results:
            boxes = result.boxes
            for box in boxes:
                cls = int(box.cls[0])
                if cls == self.person_class:
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    conf = float(box.conf[0])
                    detections.append((int(x1), int(y1), int(x2), int(y2), conf))

        return detections

    def is_guard_present(self, frame: np.ndarray, conf_threshold: float = 0.5) -> bool:
        detections = self.detect_person(frame, conf_threshold)

        if detections:
            self.last_detection_time = datetime.utcnow()
            return True

        return False

    def get_presence_status(self) -> dict:
        if self.last_detection_time is None:
            return {
                "present": False,
                "last_seen": None,
                "minutes_since_last_seen": None
            }

        minutes_since = (datetime.utcnow() - self.last_detection_time).total_seconds() / 60

        return {
            "present": minutes_since < 1,
            "last_seen": self.last_detection_time.isoformat(),
            "minutes_since_last_seen": int(minutes_since)
        }

    def draw_detections(self, frame: np.ndarray, detections: List[Tuple[int, int, int, int, float]]) -> np.ndarray:
        output = frame.copy()
        for (x1, y1, x2, y2, conf) in detections:
            cv2.rectangle(output, (x1, y1), (x2, y2), (255, 0, 0), 2)
            cv2.putText(output, f"Guard {conf:.2f}", (x1, y1 - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
        return output

    def detect_motion(self, frame1: np.ndarray, frame2: np.ndarray, threshold: int = 25) -> bool:
        diff = cv2.absdiff(frame1, frame2)
        gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5, 5), 0)
        _, thresh = cv2.threshold(blur, threshold, 255, cv2.THRESH_BINARY)

        dilated = cv2.dilate(thresh, None, iterations=3)
        contours, _ = cv2.findContours(dilated, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        significant_motion = False
        for contour in contours:
            if cv2.contourArea(contour) > 1000:
                significant_motion = True
                break

        return significant_motion
