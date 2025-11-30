# License Plate Detection Training Guide

Complete guide to train your custom YOLOv8 license plate detector.

---

## 📋 Prerequisites

1. **Dataset prepared** (see `DATASET_PREPARATION_GUIDE.md`)
2. **Python environment** with dependencies installed
3. **GPU recommended** (but CPU works, just slower)

---

## 🚀 Quick Start

### 1. Prepare Your Dataset

```bash
cd project/backend

# Create dataset structure
python prepare_dataset.py --create-structure ./license_plate_dataset

# Organize your images and labels into train/val/test folders
# (See DATASET_PREPARATION_GUIDE.md for details)
```

### 2. Train the Model

```bash
# Basic training (CPU)
python train_plate_detector.py \
    --dataset ./license_plate_dataset \
    --epochs 100 \
    --batch 16 \
    --device cpu

# GPU training (faster)
python train_plate_detector.py \
    --dataset ./license_plate_dataset \
    --epochs 100 \
    --batch 32 \
    --device 0  # Use GPU 0
```

### 3. Use the Trained Model

```bash
# Copy best model to backend directory
cp runs/plate_detection/train/weights/best.pt ./custom_plate_model.pt
```

Then update `cv_modules/plate_detector.py` to use the custom model (see below).

---

## 📊 Training Parameters

### Model Sizes

| Size | Speed | Accuracy | Use Case |
|------|-------|----------|----------|
| `n` (nano) | Fastest | Good | Real-time, CPU |
| `s` (small) | Fast | Better | Balanced |
| `m` (medium) | Medium | Best | High accuracy |
| `l` (large) | Slow | Excellent | Maximum accuracy |
| `x` (xlarge) | Slowest | Excellent | Research |

**Recommendation**: Start with `n` or `s` for faster training, then try `m` if needed.

### Epochs

- **Minimum**: 50 epochs
- **Recommended**: 100-200 epochs
- **Maximum**: 300+ (diminishing returns)

### Batch Size

- **CPU**: 8-16
- **GPU (8GB)**: 16-32
- **GPU (16GB+)**: 32-64

### Image Size

- **Default**: 640x640
- **Larger**: 1280x1280 (better accuracy, slower)
- **Smaller**: 416x416 (faster, less accurate)

---

## 🎯 Training Commands

### Basic Training

```bash
python train_plate_detector.py \
    --dataset ./license_plate_dataset \
    --model-size n \
    --epochs 100 \
    --batch 16 \
    --device cpu
```

### Advanced Training (GPU)

```bash
python train_plate_detector.py \
    --dataset ./license_plate_dataset \
    --model-size s \
    --epochs 200 \
    --batch 32 \
    --imgsz 640 \
    --device 0
```

### Resume Training

If training was interrupted:

```bash
python train_plate_detector.py \
    --dataset ./license_plate_dataset \
    --resume
```

---

## 📈 Monitoring Training

### During Training

The script will show:
- Loss curves (train/val)
- mAP (mean Average Precision)
- Precision/Recall
- Training progress

### After Training

Check results in:
```
runs/plate_detection/train/
├── weights/
│   ├── best.pt      # Best model (use this!)
│   └── last.pt      # Last checkpoint
├── results.png      # Training curves
├── confusion_matrix.png
└── ...
```

### Key Metrics

- **mAP50**: Mean Average Precision at IoU=0.5 (target: >0.8)
- **mAP50-95**: mAP at IoU 0.5-0.95 (target: >0.5)
- **Precision**: How many detections are correct
- **Recall**: How many plates are found

---

## 🔧 Using the Trained Model

### Update Plate Detector

Edit `cv_modules/plate_detector.py`:

```python
class PlateDetector:
    def __init__(self, yolo_model_path: str = "custom_plate_model.pt"):  # Changed default
        self.yolo = YOLO(yolo_model_path)
        # ... rest of code
```

### Update Detection Method

Modify `detect_and_read_plate` to use YOLO for plate detection:

```python
def detect_and_read_plate(self, frame: np.ndarray) -> Optional[Tuple[str, Tuple[int, int, int, int]]]:
    """Use custom trained YOLO model for plate detection"""
    # Detect plates using YOLO
    results = self.yolo(frame, conf=0.25, verbose=False)
    
    for result in results:
        boxes = result.boxes
        for box in boxes:
            cls = int(box.cls[0])
            if cls == 0:  # license_plate class
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                plate_roi = frame[int(y1):int(y2), int(x1):int(x2)]
                
                if plate_roi.size == 0:
                    continue
                
                # Extract text using OCR
                plate_text = self.extract_text(plate_roi)
                
                if plate_text:
                    return (plate_text, (int(x1), int(y1), int(x2), int(y2)))
    
    return None
```

---

## 🎨 Training Tips

### 1. Start Small
- Begin with 50-100 epochs
- Use small model (nano)
- Test results before full training

### 2. Monitor Overfitting
- Watch validation loss vs training loss
- If validation loss increases while training decreases → overfitting
- Solution: More data, data augmentation, early stopping

### 3. Data Augmentation
The training script includes augmentation, but you can adjust:
- Rotation, scaling, flipping
- Color adjustments (brightness, contrast)
- Noise addition

### 4. Learning Rate
- Default: Auto (YOLOv8 handles this)
- If training unstable: Lower learning rate
- If training too slow: Higher learning rate (rarely needed)

### 5. Early Stopping
- Monitor validation mAP
- Stop if no improvement for 20-30 epochs
- Save best model automatically

---

## 🐛 Troubleshooting

### Problem: Out of Memory

**Solution**:
- Reduce batch size: `--batch 8`
- Reduce image size: `--imgsz 416`
- Use smaller model: `--model-size n`

### Problem: Low Accuracy

**Solutions**:
1. **More data**: Collect more images (aim for 500+)
2. **Better annotations**: Ensure bounding boxes are accurate
3. **Longer training**: Increase epochs to 200+
4. **Larger model**: Try `--model-size s` or `m`
5. **Check dataset**: Verify labels are correct

### Problem: Training Too Slow

**Solutions**:
1. **Use GPU**: `--device 0`
2. **Smaller model**: `--model-size n`
3. **Smaller images**: `--imgsz 416`
4. **Reduce epochs**: Start with 50

### Problem: Model Not Detecting

**Solutions**:
1. **Check confidence threshold**: Lower to 0.1-0.2
2. **Verify model loaded**: Check file path
3. **Test on training images**: Should work on seen data
4. **Check input format**: Ensure images are correct size/format

---

## 📊 Expected Results

### Good Performance
- **mAP50**: >0.8
- **mAP50-95**: >0.5
- **Precision**: >0.85
- **Recall**: >0.80

### Excellent Performance
- **mAP50**: >0.9
- **mAP50-95**: >0.7
- **Precision**: >0.90
- **Recall**: >0.85

---

## 🔄 Iterative Improvement

1. **Train initial model** (100 epochs)
2. **Test on validation set**
3. **Identify failure cases**:
   - Plates not detected
   - False positives
   - Wrong bounding boxes
4. **Collect more data** for failure cases
5. **Retrain** with expanded dataset
6. **Repeat** until satisfied

---

## 📁 File Structure After Training

```
project/backend/
├── custom_plate_model.pt          # Your trained model (copy here)
├── train_plate_detector.py       # Training script
├── prepare_dataset.py             # Dataset preparation
├── license_plate_dataset/        # Your dataset
│   ├── train/
│   ├── val/
│   └── test/
└── runs/                         # Training outputs
    └── plate_detection/
        └── train/
            ├── weights/
            │   ├── best.pt       # Use this!
            │   └── last.pt
            └── results.png
```

---

## 🚀 Next Steps

1. **Train your model** using the commands above
2. **Copy best.pt** to `custom_plate_model.pt`
3. **Update plate_detector.py** to use custom model
4. **Test on videos** to see improvements
5. **Iterate** if needed (more data, longer training)

---

## 💡 Pro Tips

1. **Use GPU**: Training is 10-50x faster on GPU
2. **Save checkpoints**: Training script saves automatically
3. **Monitor metrics**: Watch mAP and loss curves
4. **Test frequently**: Validate on real videos early
5. **Version control**: Keep track of dataset versions and model iterations

---

**Happy Training! 🎉**

For dataset preparation, see `DATASET_PREPARATION_GUIDE.md`.

