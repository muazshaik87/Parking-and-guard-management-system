# Models Documentation

## Overview

This system uses **PRETRAINED models** by default. All models are automatically downloaded on first use.

---

## Models Used

### 1. **YOLOv8 Nano (yolov8n.pt)** - Pretrained
- **Location**: Automatically downloaded to `~/.ultralytics/` (or system cache) on first use
- **Purpose**: 
  - Vehicle detection (cars, motorcycles, buses, trucks)
  - Person detection (for guard monitoring)
  - General object detection
- **Training Data**: COCO dataset (80 classes, 330K images)
- **Model Size**: ~6 MB
- **Accuracy**: Good for general object detection
- **Speed**: Fast (optimized for real-time)

**Used in:**
- `cv_modules/vehicle_detector.py` - Detects vehicles (classes: 2, 3, 5, 7)
- `cv_modules/guard_monitor.py` - Detects persons (class: 0)
- `cv_modules/plate_detector.py` - Available but currently uses heuristic detection

---

### 2. **EasyOCR** - Pretrained
- **Location**: Automatically downloaded to `~/.EasyOCR/model/` on first use
- **Purpose**: Text recognition (OCR) for license plates
- **Languages**: English (`['en']`)
- **Model Size**: ~100-200 MB (first download)
- **Training Data**: Multiple datasets (synthetic + real-world text)
- **Accuracy**: Good for clear, well-lit license plates

**Used in:**
- `cv_modules/plate_detector.py` - Extracts text from detected license plate regions

---

## Current Implementation

### License Plate Detection
Currently uses **heuristic/contour-based detection** (not YOLO):
- Edge detection (Canny)
- Contour finding
- Aspect ratio filtering
- This is faster but less accurate than YOLO-based detection

**Note**: YOLO model is loaded but not actively used for plate detection in the current implementation.

---

## Model Download Behavior

### First Run
When you first run the system:
1. **YOLOv8**: Downloads `yolov8n.pt` (~6 MB) - takes 5-10 seconds
2. **EasyOCR**: Downloads OCR models (~100-200 MB) - takes 30-60 seconds
3. **Total first-time setup**: 1-2 minutes

### Subsequent Runs
- Models are cached locally
- No re-download needed
- Faster startup (just loading models into memory)

---

## Model Locations (Default)

### Windows
- **YOLOv8**: `C:\Users\<username>\.ultralytics\weights\yolov8n.pt`
- **EasyOCR**: `C:\Users\<username>\.EasyOCR\model\`

### Linux/Mac
- **YOLOv8**: `~/.ultralytics/weights/yolov8n.pt`
- **EasyOCR**: `~/.EasyOCR/model/`

---

## Using Custom Trained Models

### Option 1: Replace YOLOv8 Model

To use a custom-trained YOLOv8 model for license plates:

1. **Train your model** (using Ultralytics YOLOv8):
   ```python
   from ultralytics import YOLO
   model = YOLO('yolov8n.pt')  # Start from pretrained
   model.train(data='your_plate_dataset.yaml', epochs=100)
   ```

2. **Save the trained model** (e.g., `custom_plate_model.pt`)

3. **Update the code** in `cv_modules/plate_detector.py`:
   ```python
   class PlateDetector:
       def __init__(self, yolo_model_path: str = "custom_plate_model.pt"):
           self.yolo = YOLO(yolo_model_path)
           # ... rest of code
   ```

4. **Place the model file** in `project/backend/` directory

### Option 2: Use Custom EasyOCR Model

EasyOCR doesn't support custom training easily. For custom OCR, consider:
- **Tesseract OCR** (can be trained with custom data)
- **PaddleOCR** (supports custom training)
- **Custom PyTorch/TensorFlow OCR models**

---

## Model Performance

### YOLOv8 Nano (yolov8n.pt)
- **Speed**: ~10-30 FPS on CPU, ~100+ FPS on GPU
- **Accuracy**: 
  - Vehicle detection: ~85-90% mAP
  - Person detection: ~90-95% mAP
- **Best for**: Real-time detection, general objects

### EasyOCR
- **Speed**: ~1-5 FPS (depends on image size)
- **Accuracy**: 
  - Clear plates: ~90-95%
  - Blurry/dark plates: ~60-70%
- **Best for**: English text, clear images

---

## Improving Accuracy

### For License Plates

1. **Use YOLO for plate detection** (instead of heuristic):
   - Train YOLOv8 on license plate dataset
   - Better accuracy for plates at various angles/distances

2. **Improve image preprocessing**:
   - Better lighting
   - Higher resolution cameras
   - Image enhancement (contrast, sharpening)

3. **Use region-specific OCR**:
   - Train EasyOCR on your country's license plate format
   - Or use country-specific OCR models

### For Vehicle Detection

1. **Use larger YOLO model**:
   - `yolov8s.pt` (small) - better accuracy, slower
   - `yolov8m.pt` (medium) - even better, slower
   - `yolov8l.pt` (large) - best accuracy, slowest

2. **Fine-tune on your data**:
   - Collect images from your parking lot
   - Annotate vehicles
   - Train YOLOv8 on your dataset

---

## Model Training Resources

### YOLOv8 Training
- **Documentation**: https://docs.ultralytics.com/
- **Dataset Format**: YOLO format (images + .txt annotations)
- **Tools**: 
  - LabelImg (annotation tool)
  - Roboflow (dataset management)

### License Plate Dataset Sources
- **OpenALPR**: https://github.com/openalpr/openalpr
- **CCPD Dataset**: Chinese license plates
- **UFPR-ALPR Dataset**: Brazilian license plates
- **Create your own**: Collect and annotate your own data

---

## Summary

✅ **All models are PRETRAINED by default**
- YOLOv8: Pretrained on COCO dataset
- EasyOCR: Pretrained on text recognition datasets

✅ **Models download automatically on first use**
- No manual download needed
- Cached for future use

✅ **Can be replaced with custom-trained models**
- Train on your specific data
- Better accuracy for your use case
- Requires dataset collection and annotation

---

## Quick Reference

| Model | Type | Size | Download Time | Accuracy |
|-------|------|------|---------------|----------|
| YOLOv8n | Pretrained | ~6 MB | 5-10 sec | Good |
| EasyOCR | Pretrained | ~150 MB | 30-60 sec | Good |
| Custom YOLO | User-trained | Varies | N/A | Better (if trained well) |

---

**Note**: The current implementation prioritizes speed and ease of setup. For production use with specific requirements, consider training custom models on your data.

