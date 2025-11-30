# License Plate Dataset Preparation Guide

This guide will help you prepare your license plate images for training a custom YOLOv8 model.

## 📋 Overview

To train a custom license plate detector, you need:
1. **Images** with license plates
2. **Annotations** (bounding boxes around plates)
3. **YOLO format** dataset structure

---

## 📁 Dataset Structure

Your dataset should follow this structure:

```
license_plate_dataset/
├── train/
│   ├── images/          # Training images
│   └── labels/         # Training labels (.txt files)
├── val/
│   ├── images/         # Validation images
│   └── labels/         # Validation labels (.txt files)
└── test/               # Optional
    ├── images/
    └── labels/
```

---

## 🖼️ Step 1: Collect Images

### Image Requirements
- **Format**: JPG or PNG
- **Minimum**: 100+ images (more is better, aim for 500+)
- **Variety**: 
  - Different lighting conditions (day, night, cloudy)
  - Different angles (front, rear, side)
  - Different distances (close, far)
  - Different plate types (if applicable)
  - Different vehicle types (cars, trucks, motorcycles)

### Sources
- Your own camera/video recordings
- Public datasets (see Resources section)
- Screenshots from videos
- Online image collections (with proper licensing)

---

## 🏷️ Step 2: Annotate Images

You need to draw bounding boxes around license plates in each image.

### Option A: Using LabelImg (Recommended)

1. **Install LabelImg**:
   ```bash
   pip install labelimg
   # OR
   pip install PyQt5
   pip install labelImg
   ```

2. **Run LabelImg**:
   ```bash
   labelimg
   ```

3. **Setup**:
   - Click "Open Dir" → Select your images folder
   - Click "Change Save Dir" → Select where to save labels
   - Select "YOLO" format (top right)
   - Create class: `license_plate` (class ID: 0)

4. **Annotate**:
   - Press `W` to create bounding box
   - Draw box around license plate
   - Select class: `license_plate`
   - Press `Ctrl+S` to save
   - Press `D` for next image

### Option B: Using LabelMe

1. **Install LabelMe**:
   ```bash
   pip install labelme
   ```

2. **Run LabelMe**:
   ```bash
   labelme
   ```

3. **Annotate**:
   - Open image
   - Create rectangle around plate
   - Save as JSON
   - Use `prepare_dataset.py` to convert to YOLO format

### Option C: Using Roboflow (Online)

1. Go to [Roboflow](https://roboflow.com)
2. Create account and new project
3. Upload images
4. Annotate online
5. Export in YOLO format

---

## 📝 Step 3: YOLO Label Format

Each image needs a corresponding `.txt` file with the same name.

**Format**: `class_id center_x center_y width height`

All values are normalized (0.0 to 1.0).

**Example** (`image001.jpg` → `image001.txt`):
```
0 0.5 0.5 0.2 0.1
```

This means:
- Class 0 (license_plate)
- Center at (50%, 50%) of image
- Width: 20% of image width
- Height: 10% of image height

---

## 🔧 Step 4: Prepare Dataset

### Using the Preparation Script

```bash
cd project/backend

# Create dataset structure
python prepare_dataset.py --create-structure ./license_plate_dataset

# If using LabelMe, convert JSON to YOLO format
python prepare_dataset.py --convert-labelme ./labelme_annotations --output ./license_plate_dataset/train

# Split dataset into train/val/test
python prepare_dataset.py --split \
    --images ./all_images \
    --labels ./all_labels \
    --output ./license_plate_dataset
```

### Manual Preparation

1. **Organize images**:
   ```bash
   mkdir -p license_plate_dataset/{train,val,test}/{images,labels}
   ```

2. **Split images** (recommended ratios):
   - Train: 70%
   - Val: 20%
   - Test: 10%

3. **Copy images and labels** to respective folders

---

## ✅ Step 5: Verify Dataset

Check your dataset:

```bash
# Count images
find license_plate_dataset/train/images -type f | wc -l
find license_plate_dataset/val/images -type f | wc -l

# Check label format
head -n 1 license_plate_dataset/train/labels/image001.txt
# Should output: 0 0.5 0.5 0.2 0.1 (or similar)
```

---

## 🎯 Step 6: Create Dataset Configuration

The training script will create `dataset.yaml` automatically, but you can create it manually:

```yaml
path: /absolute/path/to/license_plate_dataset
train: train/images
val: val/images
test: test/images  # optional

nc: 1  # number of classes
names: ['license_plate']  # class names
```

---

## 📊 Recommended Dataset Sizes

| Use Case | Minimum | Recommended | Optimal |
|----------|---------|--------------|---------|
| Proof of concept | 50 | 100 | 200+ |
| Production | 200 | 500 | 1000+ |
| High accuracy | 500 | 1000 | 2000+ |

---

## 🔍 Quality Checklist

Before training, ensure:
- ✅ All images have corresponding label files
- ✅ Labels are in YOLO format (normalized 0-1)
- ✅ Bounding boxes are tight around plates
- ✅ No duplicate images
- ✅ Good variety in dataset
- ✅ Train/val/test split is done

---

## 🛠️ Tools for Annotation

1. **LabelImg** (Desktop, Free)
   - Best for YOLO format
   - Fast and simple
   - [GitHub](https://github.com/heartexlabs/labelImg)

2. **LabelMe** (Desktop, Free)
   - More features
   - JSON format (convert to YOLO)
   - [GitHub](https://github.com/wkentaro/labelme)

3. **Roboflow** (Online, Free tier available)
   - Cloud-based
   - Team collaboration
   - Auto-augmentation
   - [Website](https://roboflow.com)

4. **CVAT** (Web-based, Free)
   - Advanced features
   - Video annotation
   - [Website](https://cvat.org)

---

## 📚 Public Datasets (Optional)

You can combine with public datasets:

1. **CCPD Dataset** (Chinese plates)
   - [GitHub](https://github.com/detectRecog/CCPD)

2. **UFPR-ALPR Dataset** (Brazilian plates)
   - [Website](http://www.inf.ufpr.br/vri/databases/ufpr-alpr-dataset/)

3. **OpenALPR** (Various)
   - [Website](https://github.com/openalpr/openalpr)

---

## 🚀 Next Steps

Once your dataset is ready:

1. **Train the model**:
   ```bash
   python train_plate_detector.py --dataset ./license_plate_dataset --epochs 100
   ```

2. **Use the trained model**:
   - Copy `runs/plate_detection/train/weights/best.pt` to `project/backend/custom_plate_model.pt`
   - Update `plate_detector.py` to use the custom model

See `TRAINING_GUIDE.md` for detailed training instructions.

---

## 💡 Tips

1. **More data = Better model**: Aim for at least 500 images
2. **Quality over quantity**: Well-annotated images are better than many poor ones
3. **Variety matters**: Include different conditions, angles, distances
4. **Validate annotations**: Check a few labels manually
5. **Augmentation**: The training script includes augmentation, but more variety in source data helps

---

## ❓ Troubleshooting

**Problem**: Labels not found
- **Solution**: Ensure label files have same name as images (except extension)

**Problem**: Wrong format
- **Solution**: Check label file contains: `class_id center_x center_y width height` (all normalized 0-1)

**Problem**: No detections after training
- **Solution**: 
  - Check dataset quality
  - Increase training epochs
  - Verify annotations are correct
  - Try larger model (s, m, l instead of n)

---

**Ready to train?** See `TRAINING_GUIDE.md` for the next steps!

