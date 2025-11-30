# Custom License Plate Detection Training - Quick Start

This guide provides everything you need to train a custom YOLOv8 model for license plate detection.

---

## 📚 Documentation Files

1. **`DATASET_PREPARATION_GUIDE.md`** - How to collect and annotate images
2. **`TRAINING_GUIDE.md`** - Complete training instructions
3. **`CUSTOM_MODEL_SETUP.md`** - How to use your trained model

---

## 🚀 Quick Start (5 Steps)

### Option A: Use Pre-existing Dataset (Recommended - 5 minutes)

```bash
cd project/backend

# 1. Install Kaggle API
pip install kaggle

# 2. Download dataset (already in YOLO format!)
kaggle datasets download -d andrewmvd/car-plate-detection -p ../datasets/
cd ../datasets
unzip car-plate-detection.zip -d car-plate-detection/

# 3. Train directly
cd ../../backend
python train_plate_detector.py --dataset ../datasets/car-plate-detection --epochs 100
```

**See `QUICK_DATASET_SETUP.md` for detailed instructions!**

### Option B: Create Your Own Dataset

```bash
cd project/backend

# Create dataset structure
python prepare_dataset.py --create-structure ./license_plate_dataset

# Organize your images:
# - Collect 200+ images with license plates
# - Annotate using LabelImg (see DATASET_PREPARATION_GUIDE.md)
# - Place in train/val/test folders
```

### 2. Train Model

```bash
# CPU training (slower but works)
python train_plate_detector.py \
    --dataset ./license_plate_dataset \
    --epochs 100 \
    --batch 16 \
    --device cpu

# GPU training (much faster)
python train_plate_detector.py \
    --dataset ./license_plate_dataset \
    --epochs 100 \
    --batch 32 \
    --device 0
```

### 3. Copy Trained Model

```bash
# Copy best model to backend directory
cp runs/plate_detection/train/weights/best.pt custom_plate_model.pt
```

### 4. Restart Backend

```bash
# Stop current server (Ctrl+C)
# Restart
python main.py
```

The system will automatically detect and use `custom_plate_model.pt`!

### 5. Test

Upload a video and check if plates are detected better than before.

---

## 📋 What You Need

### Option A: Use Existing Dataset (Easiest)
- **Kaggle account**: Free, takes 2 minutes to create
- **Time**: 5 minutes to download and start training
- **See**: `QUICK_DATASET_SETUP.md` and `DATASET_SOURCES.md`

### Option B: Create Your Own Dataset
- **Images**: 200+ images with license plates (more = better)
- **Annotations**: Bounding boxes around plates (use LabelImg)
- **Time**: 
  - Dataset preparation: 2-4 hours (for 200 images)
  - Training: 1-4 hours (depending on GPU/CPU)

---

## 🎯 Expected Results

After training with a good dataset:
- **Detection accuracy**: 85-95% (vs 60-70% with pretrained)
- **Better handling**: Your specific plate types, angles, lighting
- **Fewer false positives**: Trained on your data

---

## 📖 Detailed Guides

- **Want to use existing datasets?** → Read `QUICK_DATASET_SETUP.md` and `DATASET_SOURCES.md`
- **New to annotation?** → Read `DATASET_PREPARATION_GUIDE.md`
- **Ready to train?** → Read `TRAINING_GUIDE.md`
- **Model trained?** → Read `CUSTOM_MODEL_SETUP.md`

---

## 💡 Tips

1. **Start small**: Train with 50-100 images first to test the pipeline
2. **Iterate**: Add more data based on failure cases
3. **Use GPU**: Training is 10-50x faster on GPU
4. **Monitor**: Watch training metrics (mAP, loss)

---

## 🆘 Need Help?

- **Dataset issues?** → See `DATASET_PREPARATION_GUIDE.md`
- **Training errors?** → See `TRAINING_GUIDE.md` troubleshooting section
- **Model not working?** → See `CUSTOM_MODEL_SETUP.md`

---

**Ready to start?** Begin with `DATASET_PREPARATION_GUIDE.md`! 🚀

