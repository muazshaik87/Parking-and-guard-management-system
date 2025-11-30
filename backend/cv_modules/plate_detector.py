import cv2
import numpy as np
from ultralytics import YOLO
from typing import List, Tuple, Optional
import easyocr
import re
import os

class PlateDetector:
    def __init__(self, yolo_model_path: str = None, use_custom_plate_model: bool = False):
        """
        Initialize plate detector.
        
        Args:
            yolo_model_path: Path to YOLO model. If None, uses default.
            use_custom_plate_model: If True, uses custom trained plate model for direct plate detection.
                                   If False, uses pretrained model for vehicle detection + heuristic for plates.
        """
        # Check if custom plate model exists
        custom_model_path = "custom_plate_model.pt"
        if use_custom_plate_model and os.path.exists(custom_model_path):
            self.yolo = YOLO(custom_model_path)
            self.use_custom_plate_model = True
            print(f"✅ Using custom trained plate model: {custom_model_path}")
        elif yolo_model_path:
            self.yolo = YOLO(yolo_model_path)
            self.use_custom_plate_model = use_custom_plate_model
        else:
            self.yolo = YOLO("yolov8n.pt")
            self.use_custom_plate_model = False
        
        # Use CPU if GPU not available, and allow_overflow for better compatibility
        try:
            self.reader = easyocr.Reader(['en'], gpu=False, verbose=False)
        except Exception:
            # Fallback to CPU if GPU fails
            self.reader = easyocr.Reader(['en'], gpu=False, verbose=False)
        self.vehicle_classes = [2, 3, 5, 7]  # car, motorcycle, bus, truck

    def detect_vehicles(self, frame: np.ndarray, conf_threshold: float = 0.3) -> List[Tuple[int, int, int, int, float]]:
        """Detect vehicles in frame to narrow down search area for license plates"""
        results = self.yolo(frame, conf=conf_threshold, verbose=False)
        detections = []
        for result in results:
            boxes = result.boxes
            for box in boxes:
                cls = int(box.cls[0])
                if cls in self.vehicle_classes:
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    conf = float(box.conf[0])
                    detections.append((int(x1), int(y1), int(x2), int(y2), conf))
        return detections

    def detect_plates_heuristic(self, frame: np.ndarray, search_region: Optional[Tuple[int, int, int, int]] = None) -> List[Tuple[int, int, int, int]]:
        """Improved heuristic detection with multiple methods"""
        if search_region:
            x1, y1, x2, y2 = search_region
            roi = frame[y1:y2, x1:x2]
            if roi.size == 0:
                return []
            frame_to_process = roi
            offset_x, offset_y = x1, y1
        else:
            frame_to_process = frame
            offset_x, offset_y = 0, 0

        gray = cv2.cvtColor(frame_to_process, cv2.COLOR_BGR2GRAY)
        
        # Method 1: Canny edge detection with multiple thresholds
        plates = []
        for low_thresh in [30, 50, 70]:
            for high_thresh in [150, 200, 250]:
                edged = cv2.Canny(gray, low_thresh, high_thresh)
                # Dilate to connect broken edges
                kernel = np.ones((3, 3), np.uint8)
                edged = cv2.dilate(edged, kernel, iterations=1)
                
                contours, _ = cv2.findContours(edged, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
                contours = sorted(contours, key=cv2.contourArea, reverse=True)[:20]
                
                for contour in contours:
                    perimeter = cv2.arcLength(contour, True)
                    if perimeter < 50:
                        continue
                    approx = cv2.approxPolyDP(contour, 0.02 * perimeter, True)
                    
                    if len(approx) >= 4:  # Allow more flexibility
                        x, y, w, h = cv2.boundingRect(approx)
                        aspect_ratio = w / float(h) if h > 0 else 0
                        
                        # More lenient aspect ratio (plates can vary)
                        if 1.5 <= aspect_ratio <= 6.0 and w > 40 and h > 10:
                            plates.append((x + offset_x, y + offset_y, x + w + offset_x, y + h + offset_y))
        
        # Method 2: MSER (Maximally Stable Extremal Regions) for text regions
        try:
            mser = cv2.MSER_create()
            regions, _ = mser.detectRegions(gray)
            for region in regions:
                if len(region) > 10:
                    x, y, w, h = cv2.boundingRect(region)
                    aspect_ratio = w / float(h) if h > 0 else 0
                    if 1.5 <= aspect_ratio <= 6.0 and w > 40 and h > 10:
                        plates.append((x + offset_x, y + offset_y, x + w + offset_x, y + h + offset_y))
        except:
            pass  # MSER might not be available in all OpenCV versions
        
        # Remove duplicates and sort by area
        unique_plates = []
        seen = set()
        for plate in plates:
            key = tuple(plate)
            if key not in seen:
                seen.add(key)
                unique_plates.append(plate)
        
        # Sort by area (larger first)
        unique_plates.sort(key=lambda p: (p[2] - p[0]) * (p[3] - p[1]), reverse=True)
        return unique_plates[:10]  # Return top 10 candidates

    def preprocess_plate(self, plate_image: np.ndarray) -> List[np.ndarray]:
        """Generate multiple preprocessed versions for better OCR"""
        preprocessed = []
        
        if plate_image.size == 0:
            return []
        
        # Ensure minimum size
        h, w = plate_image.shape[:2]
        if h < 20 or w < 60:
            plate_image = cv2.resize(plate_image, (max(60, w * 3), max(20, h * 3)), interpolation=cv2.INTER_CUBIC)
        
        # Convert to grayscale
        if len(plate_image.shape) == 3:
            gray = cv2.cvtColor(plate_image, cv2.COLOR_BGR2GRAY)
        else:
            gray = plate_image.copy()
        
        # Method 1: Resize + Denoise + OTSU
        resized1 = cv2.resize(gray, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
        denoised1 = cv2.fastNlMeansDenoising(resized1, h=10)
        _, binary1 = cv2.threshold(denoised1, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        preprocessed.append(cv2.cvtColor(binary1, cv2.COLOR_GRAY2BGR))
        
        # Method 2: Adaptive threshold
        resized2 = cv2.resize(gray, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
        adaptive = cv2.adaptiveThreshold(resized2, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
        preprocessed.append(cv2.cvtColor(adaptive, cv2.COLOR_GRAY2BGR))
        
        # Method 3: CLAHE (Contrast Limited Adaptive Histogram Equalization)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        resized3 = cv2.resize(gray, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
        clahe_img = clahe.apply(resized3)
        _, binary3 = cv2.threshold(clahe_img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        preprocessed.append(cv2.cvtColor(binary3, cv2.COLOR_GRAY2BGR))
        
        # Method 4: Original resized (for clear images)
        resized4 = cv2.resize(gray, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
        preprocessed.append(cv2.cvtColor(resized4, cv2.COLOR_GRAY2BGR))
        
        return preprocessed

    def extract_text(self, plate_image: np.ndarray) -> Optional[str]:
        """Extract text with multiple preprocessing attempts"""
        preprocessed_versions = self.preprocess_plate(plate_image)
        
        best_text = None
        best_confidence = 0
        
        for preprocessed in preprocessed_versions:
            try:
                results = self.reader.readtext(preprocessed, detail=1, paragraph=False)
                
                for (bbox, text, conf) in results:
                    # Clean text
                    cleaned = text.upper().strip()
                    cleaned = re.sub(r'[^A-Z0-9]', '', cleaned)
                    
                    # Validate: should have alphanumeric characters, reasonable length
                    if len(cleaned) >= 3 and len(cleaned) <= 15 and re.search(r'[A-Z]', cleaned) and re.search(r'[0-9]', cleaned):
                        if conf > best_confidence:
                            best_confidence = conf
                            best_text = cleaned
            except Exception:
                continue
        
        return best_text if best_text and len(best_text) >= 3 else None

    def detect_plates_yolo_direct(self, frame: np.ndarray, conf_threshold: float = 0.25) -> List[Tuple[int, int, int, int, float]]:
        """
        Directly detect license plates using custom trained YOLO model.
        This is used when a custom plate detection model is available.
        """
        results = self.yolo(frame, conf=conf_threshold, verbose=False)
        
        detections = []
        for result in results:
            boxes = result.boxes
            for box in boxes:
                cls = int(box.cls[0])
                if cls == 0:  # license_plate class (assuming single class model)
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    conf = float(box.conf[0])
                    detections.append((int(x1), int(y1), int(x2), int(y2), conf))
        
        return detections

    def detect_and_read_plate(self, frame: np.ndarray) -> Optional[Tuple[str, Tuple[int, int, int, int]]]:
        """
        Detect and read license plate from frame.
        
        If custom plate model is available, uses YOLO for direct plate detection.
        Otherwise, uses vehicle detection + heuristic plate detection.
        """
        # Strategy 1: Use custom trained YOLO model for direct plate detection (best accuracy)
        if self.use_custom_plate_model:
            plates = self.detect_plates_yolo_direct(frame, conf_threshold=0.25)
            
            # Sort by confidence (highest first)
            plates.sort(key=lambda x: x[4], reverse=True)
            
            for (x1, y1, x2, y2, conf) in plates:
                plate_roi = frame[y1:y2, x1:x2]
                
                if plate_roi.size == 0:
                    continue
                
                plate_text = self.extract_text(plate_roi)
                
                if plate_text:
                    return (plate_text, (x1, y1, x2, y2))
            
            return None
        
        # Strategy 2: Find vehicles first, then search for plates in vehicle regions
        vehicles = self.detect_vehicles(frame, conf_threshold=0.3)
        
        # Search for plates in vehicle regions (more accurate)
        for (vx1, vy1, vx2, vy2, vconf) in vehicles:
            # Expand vehicle region slightly to include front/rear
            margin = 20
            search_region = (
                max(0, vx1 - margin),
                max(0, vy1 - margin),
                min(frame.shape[1], vx2 + margin),
                min(frame.shape[0], vy2 + margin)
            )
            
            plates = self.detect_plates_heuristic(frame, search_region)
            
            for (x1, y1, x2, y2) in plates:
                plate_roi = frame[y1:y2, x1:x2]
                
                if plate_roi.size == 0:
                    continue
                
                plate_text = self.extract_text(plate_roi)
                
                if plate_text:
                    return (plate_text, (x1, y1, x2, y2))
        
        # Strategy 3: If no vehicles found or no plates in vehicles, search entire frame
        plates = self.detect_plates_heuristic(frame)
        
        for (x1, y1, x2, y2) in plates:
            plate_roi = frame[y1:y2, x1:x2]
            
            if plate_roi.size == 0:
                continue
            
            plate_text = self.extract_text(plate_roi)
            
            if plate_text:
                return (plate_text, (x1, y1, x2, y2))
        
        return None

    def draw_plate_box(self, frame: np.ndarray, bbox: Tuple[int, int, int, int], text: str) -> np.ndarray:
        output = frame.copy()
        x1, y1, x2, y2 = bbox
        cv2.rectangle(output, (x1, y1), (x2, y2), (0, 255, 255), 2)
        cv2.putText(output, text, (x1, y1 - 10),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        return output
