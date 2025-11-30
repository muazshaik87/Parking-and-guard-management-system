# License Plate Dataset Sources

Complete guide to download and use pre-existing license plate datasets for training.

---

## 🎯 Top Recommended Datasets

### 1. **CCPD Dataset** (Chinese License Plates) ⭐⭐⭐⭐⭐
- **Size**: ~300K images
- **Format**: Images with annotations
- **Source**: GitHub
- **Link**: https://github.com/detectRecog/CCPD
- **Pros**: Large, well-annotated, various conditions
- **Cons**: Chinese plates (may need adaptation)

### 2. **UFPR-ALPR Dataset** (Brazilian License Plates) ⭐⭐⭐⭐
- **Size**: ~4,500 images
- **Format**: Images + XML annotations
- **Source**: Academic
- **Link**: http://www.inf.ufpr.br/vri/databases/ufpr-alpr-dataset/
- **Pros**: Good quality, well-documented
- **Cons**: Brazilian format

### 3. **OpenALPR Benchmark Dataset** ⭐⭐⭐⭐
- **Size**: ~100K images
- **Format**: Various formats
- **Source**: OpenALPR
- **Link**: https://github.com/openalpr/openalpr
- **Pros**: Large, diverse
- **Cons**: May need format conversion

### 4. **Car License Plate Detection Dataset (Kaggle)** ⭐⭐⭐⭐
- **Size**: ~400 images
- **Format**: YOLO format (ready to use!)
- **Source**: Kaggle
- **Link**: https://www.kaggle.com/datasets/andrewmvd/car-plate-detection
- **Pros**: Already in YOLO format, easy to use
- **Cons**: Smaller dataset

### 5. **License Plate Detection Dataset (Kaggle)** ⭐⭐⭐
- **Size**: ~1,000 images
- **Format**: Images + annotations
- **Source**: Kaggle
- **Link**: https://www.kaggle.com/datasets/ahmedkhaledali/license-plate-detection
- **Pros**: Good variety
- **Cons**: May need format conversion

### 6. **Indian License Plate Dataset** ⭐⭐⭐
- **Size**: ~1,500 images
- **Format**: Images + annotations
- **Source**: Kaggle
- **Link**: https://www.kaggle.com/datasets/ashishjangra27/vehicle-number-plate-detection
- **Pros**: Indian format, good quality
- **Cons**: Specific format

---

## 📥 How to Download

### Method 1: Kaggle Datasets

#### Using Kaggle API (Recommended)

1. **Install Kaggle API**:
   ```bash
   pip install kaggle
   ```

2. **Setup API credentials**:
   - Go to https://www.kaggle.com/account
   - Click "Create New API Token"
   - Download `kaggle.json`
   - Place in `~/.kaggle/kaggle.json` (Linux/Mac) or `C:\Users\<username>\.kaggle\kaggle.json` (Windows)

3. **Download dataset**:
   ```bash
   # Example: Car License Plate Detection
   kaggle datasets download -d andrewmvd/car-plate-detection -p ./datasets/
   unzip ./datasets/car-plate-detection.zip -d ./datasets/car-plate-detection/
   ```

#### Using Kaggle Website

1. Go to dataset page
2. Click "Download" button
3. Extract ZIP file

### Method 2: GitHub Datasets

#### CCPD Dataset

```bash
# Clone repository
git clone https://github.com/detectRecog/CCPD.git
cd CCPD

# Download dataset (large, may take time)
# Follow instructions in repository README
```

#### OpenALPR

```bash
git clone https://github.com/openalpr/openalpr.git
cd openalpr
# Check for dataset links in documentation
```

### Method 3: Academic Datasets

#### UFPR-ALPR

1. Visit: http://www.inf.ufpr.br/vri/databases/ufpr-alpr-dataset/
2. Fill registration form
3. Download dataset
4. Extract files

---

## 🔄 Converting to YOLO Format

Most datasets need conversion to YOLO format. Use the conversion scripts below.

### Quick Conversion Script

I'll create a script to convert common formats to YOLO.

---

## 📊 Dataset Comparison

| Dataset | Size | Format | YOLO Ready? | Quality | Difficulty |
|---------|------|--------|-------------|---------|------------|
| Car Plate Detection (Kaggle) | 400 | YOLO | ✅ Yes | Good | Easy |
| CCPD | 300K | Custom | ❌ No | Excellent | Medium |
| UFPR-ALPR | 4.5K | XML | ❌ No | Good | Medium |
| License Plate Detection (Kaggle) | 1K | Custom | ❌ No | Good | Medium |
| Indian License Plate | 1.5K | Custom | ❌ No | Good | Medium |

---

## 🚀 Quick Start: Using Kaggle Dataset (Easiest)

### Step 1: Download

```bash
# Install Kaggle API
pip install kaggle

# Download Car License Plate Detection (already in YOLO format!)
kaggle datasets download -d andrewmvd/car-plate-detection -p ./datasets/
unzip ./datasets/car-plate-detection.zip -d ./datasets/car-plate-detection/
```

### Step 2: Check Structure

```bash
cd datasets/car-plate-detection
ls -la
# Should see: images/, labels/, or train/, val/, test/
```

### Step 3: Use for Training

```bash
cd project/backend

# If dataset is already in YOLO format with train/val/test:
python train_plate_detector.py --dataset ../datasets/car-plate-detection --epochs 100

# If dataset needs splitting:
python prepare_dataset.py --split \
    --images ../datasets/car-plate-detection/images \
    --labels ../datasets/car-plate-detection/labels \
    --output ./license_plate_dataset
```

---

## 📝 Detailed Dataset Information

### 1. Car License Plate Detection (Kaggle) - EASIEST ⭐

**Download**:
```bash
kaggle datasets download -d andrewmvd/car-plate-detection
```

**Structure** (usually):
```
car-plate-detection/
├── images/
│   ├── train/
│   └── val/
└── labels/
    ├── train/
    └── val/
```

**Already in YOLO format!** Just use directly.

### 2. CCPD Dataset

**Download**:
```bash
git clone https://github.com/detectRecog/CCPD.git
```

**Format**: Custom annotation format
**Conversion**: Use conversion script (see below)

### 3. UFPR-ALPR Dataset

**Download**: From website (requires registration)

**Format**: XML annotations (PASCAL VOC format)
**Conversion**: Use conversion script (see below)

---

## 🔧 Conversion Scripts

See `convert_datasets.py` for automated conversion of common formats.

---

## 💡 Recommendations

### For Quick Start (Beginner)
1. **Use Kaggle "Car License Plate Detection"** - Already in YOLO format
2. Download and use directly
3. Start training immediately

### For Better Results (Intermediate)
1. **Combine multiple datasets**:
   - Download 2-3 datasets
   - Convert to YOLO format
   - Merge into one dataset
   - Split into train/val/test

### For Production (Advanced)
1. **Use CCPD** (if you have storage)
2. Convert to YOLO format
3. Add your own images for specific cases
4. Train on combined dataset

---

## 📚 Additional Resources

### More Dataset Sources

1. **Roboflow Universe**: https://universe.roboflow.com
   - Search "license plate"
   - Many pre-annotated datasets
   - Export in YOLO format

2. **Papers with Code**: https://paperswithcode.com
   - Search "license plate detection"
   - Links to datasets used in papers

3. **Google Dataset Search**: https://datasetsearch.research.google.com
   - Search "license plate"
   - Academic and public datasets

---

## ⚠️ Important Notes

1. **License**: Check dataset licenses before commercial use
2. **Format**: Most need conversion to YOLO format
3. **Quality**: Verify annotations are correct
4. **Size**: Larger datasets = better models (but longer training)
5. **Region**: Some datasets are region-specific (Chinese, Brazilian, etc.)

---

## 🎯 Next Steps

1. **Choose a dataset** from the list above
2. **Download** using provided methods
3. **Convert to YOLO** format (if needed)
4. **Train** using `train_plate_detector.py`
5. **Test** on your videos

See `convert_datasets.py` for format conversion help!

