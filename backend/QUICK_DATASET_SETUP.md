# Quick Dataset Setup Guide

Fastest way to get a license plate dataset ready for training.

---

## 🚀 Option 1: Kaggle Dataset (Easiest - 5 minutes)

### Step 1: Install Kaggle API

```bash
pip install kaggle
```

### Step 2: Setup Kaggle Credentials

1. Go to https://www.kaggle.com/account
2. Click "Create New API Token"
3. Download `kaggle.json`
4. Place it:
   - **Windows**: `C:\Users\<your-username>\.kaggle\kaggle.json`
   - **Linux/Mac**: `~/.kaggle/kaggle.json`

### Step 3: Download Dataset

```bash
cd project/backend

# Create datasets directory
mkdir -p ../datasets

# Download Car License Plate Detection (already in YOLO format!)
kaggle datasets download -d andrewmvd/car-plate-detection -p ../datasets/

# Extract
cd ../datasets
unzip car-plate-detection.zip -d car-plate-detection/
cd car-plate-detection
```

### Step 4: Check Structure

```bash
ls -la
# Should see: train/, val/, or images/, labels/
```

### Step 5: Use for Training

```bash
cd ../../backend

# If dataset has train/val structure:
python train_plate_detector.py --dataset ../datasets/car-plate-detection --epochs 100

# If dataset needs splitting:
python prepare_dataset.py --split \
    --images ../datasets/car-plate-detection/images \
    --labels ../datasets/car-plate-detection/labels \
    --output ./license_plate_dataset

# Then train:
python train_plate_detector.py --dataset ./license_plate_dataset --epochs 100
```

**Done!** ✅ You're ready to train.

---

## 🔄 Option 2: Convert Existing Dataset

### For PASCAL VOC Format (UFPR-ALPR, etc.)

```bash
cd project/backend

# Convert XML annotations to YOLO
python convert_datasets.py \
    --format pascal_voc \
    --input /path/to/dataset/annotations \
    --output ./license_plate_dataset

# Split into train/val/test
python prepare_dataset.py --split \
    --images ./license_plate_dataset/images \
    --labels ./license_plate_dataset/labels \
    --output ./license_plate_dataset_final

# Train
python train_plate_detector.py --dataset ./license_plate_dataset_final --epochs 100
```

### For LabelMe Format

```bash
python convert_datasets.py \
    --format labelme \
    --input /path/to/labelme/annotations \
    --output ./license_plate_dataset
```

---

## 📊 Recommended Datasets (Easiest to Hardest)

### 1. ⭐⭐⭐⭐⭐ Car License Plate Detection (Kaggle)
- **Why**: Already in YOLO format
- **Time**: 5 minutes
- **Command**: `kaggle datasets download -d andrewmvd/car-plate-detection`

### 2. ⭐⭐⭐⭐ License Plate Detection (Kaggle)
- **Why**: Good variety, needs conversion
- **Time**: 15 minutes
- **Command**: `kaggle datasets download -d ahmedkhaledali/license-plate-detection`

### 3. ⭐⭐⭐ UFPR-ALPR (Academic)
- **Why**: High quality, needs conversion
- **Time**: 30 minutes (registration + conversion)
- **Link**: http://www.inf.ufpr.br/vri/databases/ufpr-alpr-dataset/

---

## 🎯 Complete Example: Kaggle Dataset

```bash
# 1. Install Kaggle
pip install kaggle

# 2. Setup credentials (download kaggle.json to ~/.kaggle/)

# 3. Download
cd project/backend
mkdir -p ../datasets
kaggle datasets download -d andrewmvd/car-plate-detection -p ../datasets/
cd ../datasets
unzip car-plate-detection.zip -d car-plate-detection/

# 4. Check structure
cd car-plate-detection
ls -la

# 5. Train (if already in YOLO format)
cd ../../backend
python train_plate_detector.py \
    --dataset ../datasets/car-plate-detection \
    --epochs 100 \
    --batch 16 \
    --device cpu
```

---

## ⚡ Quick Commands Reference

```bash
# Download Kaggle dataset
kaggle datasets download -d <dataset-name> -p ./datasets/

# Convert PASCAL VOC
python convert_datasets.py --format pascal_voc --input <xml_dir> --output <output_dir>

# Convert LabelMe
python convert_datasets.py --format labelme --input <json_dir> --output <output_dir>

# Split dataset
python prepare_dataset.py --split --images <images> --labels <labels> --output <output>

# Train model
python train_plate_detector.py --dataset <dataset_dir> --epochs 100
```

---

## 💡 Tips

1. **Start with Kaggle**: Easiest and fastest
2. **Check format first**: Some datasets are already in YOLO format
3. **Combine datasets**: Download multiple and merge for better results
4. **Verify annotations**: Check a few labels manually

---

## 🆘 Troubleshooting

### Kaggle API not working?
- Check `kaggle.json` is in correct location
- Verify API token is valid
- Try downloading from website manually

### Dataset format unknown?
- Check dataset documentation
- Look for `.xml` (PASCAL VOC), `.json` (LabelMe), or `.txt` (YOLO)
- Use `convert_datasets.py` with appropriate format

### Need help?
- See `DATASET_SOURCES.md` for more datasets
- See `DATASET_PREPARATION_GUIDE.md` for manual annotation

---

**Ready?** Start with Option 1 (Kaggle) - it's the fastest! 🚀

