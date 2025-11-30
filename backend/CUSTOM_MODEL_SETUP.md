# Custom License Plate Model Setup

Quick guide to set up and use your custom trained license plate detection model.

---

## 🎯 Overview

After training your custom YOLOv8 model on license plate images, you need to:
1. Copy the trained model to the backend directory
2. Update the configuration to use the custom model
3. Restart the backend server

---

## 📋 Step-by-Step Setup

### Step 1: Train Your Model

Follow `TRAINING_GUIDE.md` to train your model. After training, you'll have:
- `runs/plate_detection/train/weights/best.pt` (best model)
- `runs/plate_detection/train/weights/last.pt` (last checkpoint)

### Step 2: Copy Model to Backend

```bash
cd project/backend

# Copy the best model
cp runs/plate_detection/train/weights/best.pt custom_plate_model.pt
```

### Step 3: Update Configuration

The plate detector will automatically detect and use `custom_plate_model.pt` if it exists.

Alternatively, you can explicitly enable it in code:

```python
# In main.py or wherever PlateDetector is initialized
detector = PlateDetector(use_custom_plate_model=True)
```

### Step 4: Restart Backend

```bash
# Stop current server (Ctrl+C)
# Restart
python main.py
```

You should see:
```
✅ Using custom trained plate model: custom_plate_model.pt
```

---

## 🔧 Configuration Options

### Option 1: Automatic Detection (Recommended)

The detector automatically uses `custom_plate_model.pt` if it exists in the backend directory.

### Option 2: Explicit Configuration

Update `main.py`:

```python
from cv_modules.plate_detector import PlateDetector

# Use custom model
detector = PlateDetector(use_custom_plate_model=True)

# Or specify custom path
detector = PlateDetector(yolo_model_path="path/to/your/model.pt", use_custom_plate_model=True)
```

### Option 3: Environment Variable

Add to `.env` or `config.py`:

```python
USE_CUSTOM_PLATE_MODEL = True
CUSTOM_PLATE_MODEL_PATH = "custom_plate_model.pt"
```

Then in code:
```python
import os
use_custom = os.getenv("USE_CUSTOM_PLATE_MODEL", "False").lower() == "true"
detector = PlateDetector(use_custom_plate_model=use_custom)
```

---

## ✅ Verification

### Test Detection

1. **Upload a test image** using the `/api/test-detection` endpoint:
   ```bash
   curl -X POST "http://localhost:8000/api/test-detection" \
     -F "file=@test_plate_image.jpg"
   ```

2. **Check response**:
   ```json
   {
     "success": true,
     "vehicles_detected": 1,
     "plate_detected": true,
     "plate_text": "ABC123",
     "plate_bbox": [100, 200, 300, 250]
   }
   ```

3. **Process a video** and check if plates are detected

---

## 🔄 Switching Between Models

### Use Custom Model
```bash
# Ensure model exists
ls custom_plate_model.pt

# Restart server (auto-detects)
python main.py
```

### Use Pretrained Model
```bash
# Rename or remove custom model
mv custom_plate_model.pt custom_plate_model.pt.bak

# Restart server
python main.py
```

---

## 🐛 Troubleshooting

### Problem: Model Not Loading

**Check**:
1. Model file exists: `ls custom_plate_model.pt`
2. File is not corrupted
3. Model was trained correctly (check training logs)

**Solution**:
```bash
# Verify model
python -c "from ultralytics import YOLO; m = YOLO('custom_plate_model.pt'); print('Model loaded successfully')"
```

### Problem: No Detections

**Possible causes**:
1. Confidence threshold too high
2. Model not trained well
3. Input images different from training data

**Solutions**:
1. Lower confidence threshold in `detect_plates_yolo_direct()`:
   ```python
   plates = self.detect_plates_yolo_direct(frame, conf_threshold=0.1)  # Lower threshold
   ```

2. Retrain with more/better data
3. Check if model works on training images

### Problem: Wrong Detections

**Solutions**:
1. Increase confidence threshold
2. Improve training dataset
3. Add more training epochs
4. Use larger model (s, m, l instead of n)

---

## 📊 Performance Comparison

### Pretrained Model (Current)
- **Detection**: Vehicle detection + heuristic plate detection
- **Accuracy**: Moderate (~60-70%)
- **Speed**: Fast
- **Use case**: Quick setup, general purpose

### Custom Trained Model
- **Detection**: Direct YOLO plate detection
- **Accuracy**: High (~85-95% with good dataset)
- **Speed**: Fast (similar to pretrained)
- **Use case**: Production, specific plate types

---

## 💡 Best Practices

1. **Keep backup**: Save original pretrained model
2. **Version control**: Track model versions
3. **Test thoroughly**: Validate on real videos
4. **Monitor performance**: Check detection rates
5. **Iterate**: Improve model with more data

---

## 📁 File Structure

```
project/backend/
├── custom_plate_model.pt          # Your trained model (here)
├── yolov8n.pt                     # Pretrained (fallback)
├── cv_modules/
│   └── plate_detector.py          # Detector (auto-detects custom model)
├── train_plate_detector.py        # Training script
└── runs/                          # Training outputs
    └── plate_detection/
        └── train/
            └── weights/
                ├── best.pt        # Copy this to custom_plate_model.pt
                └── last.pt
```

---

## 🚀 Next Steps

1. ✅ Train your model (see `TRAINING_GUIDE.md`)
2. ✅ Copy `best.pt` to `custom_plate_model.pt`
3. ✅ Restart backend server
4. ✅ Test on videos
5. ✅ Iterate if needed (more training, better data)

---

**Your custom model is now ready to use!** 🎉

For training instructions, see `TRAINING_GUIDE.md`.
For dataset preparation, see `DATASET_PREPARATION_GUIDE.md`.

