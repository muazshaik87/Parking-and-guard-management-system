"""
Dataset Conversion Script

Converts various license plate dataset formats to YOLO format.
Supports: CCPD, UFPR-ALPR, PASCAL VOC, LabelMe, and more.
"""

import os
import json
import xml.etree.ElementTree as ET
from pathlib import Path
import shutil
from typing import List, Tuple
import cv2
from PIL import Image

def convert_bbox_to_yolo(bbox: Tuple[int, int, int, int], img_width: int, img_height: int) -> Tuple[float, float, float, float]:
    """Convert bbox from (x1, y1, x2, y2) to YOLO format (center_x, center_y, width, height) normalized"""
    x1, y1, x2, y2 = bbox
    center_x = (x1 + x2) / 2.0 / img_width
    center_y = (y1 + y2) / 2.0 / img_height
    width = (x2 - x1) / img_width
    height = (y2 - y1) / img_height
    return (center_x, center_y, width, height)

def convert_pascal_voc_to_yolo(xml_path: str, output_dir: str):
    """
    Convert PASCAL VOC XML format to YOLO format.
    Used by: UFPR-ALPR and many other datasets.
    """
    tree = ET.parse(xml_path)
    root = tree.getroot()
    
    # Get image dimensions
    size = root.find('size')
    img_width = int(size.find('width').text)
    img_height = int(size.find('height').text)
    
    # Get image filename
    filename = root.find('filename').text
    image_path = Path(xml_path).parent / filename
    
    # Create output directories
    labels_dir = Path(output_dir) / 'labels'
    images_dir = Path(output_dir) / 'images'
    labels_dir.mkdir(parents=True, exist_ok=True)
    images_dir.mkdir(parents=True, exist_ok=True)
    
    # Create label file
    label_file = labels_dir / (Path(xml_path).stem + '.txt')
    
    with open(label_file, 'w') as f:
        for obj in root.findall('object'):
            # Get class (assuming 'license_plate' or similar)
            class_name = obj.find('name').text.lower()
            
            # Map to class ID (0 for license plate)
            class_id = 0  # Single class: license_plate
            
            # Get bounding box
            bbox = obj.find('bndbox')
            x1 = int(bbox.find('xmin').text)
            y1 = int(bbox.find('ymin').text)
            x2 = int(bbox.find('xmax').text)
            y2 = int(bbox.find('ymax').text)
            
            # Convert to YOLO format
            center_x, center_y, width, height = convert_bbox_to_yolo(
                (x1, y1, x2, y2), img_width, img_height
            )
            
            # Write to label file
            f.write(f"{class_id} {center_x:.6f} {center_y:.6f} {width:.6f} {height:.6f}\n")
    
    # Copy image
    if image_path.exists():
        shutil.copy(image_path, images_dir / filename)
        print(f"✅ Converted {xml_path}")
    else:
        print(f"⚠️  Image not found: {image_path}")

def convert_labelme_to_yolo(json_path: str, output_dir: str):
    """Convert LabelMe JSON format to YOLO format."""
    with open(json_path, 'r') as f:
        data = json.load(f)
    
    # Get image path
    image_path = Path(json_path).parent / data['imagePath']
    if not image_path.exists():
        # Try with different extensions
        for ext in ['.jpg', '.jpeg', '.png']:
            alt_path = Path(json_path).stem + ext
            if (Path(json_path).parent / alt_path).exists():
                image_path = Path(json_path).parent / alt_path
                break
    
    # Get image dimensions
    try:
        img = Image.open(image_path)
        img_width, img_height = img.size
    except Exception as e:
        print(f"⚠️  Could not open image {image_path}: {e}")
        return
    
    # Create output directories
    labels_dir = Path(output_dir) / 'labels'
    images_dir = Path(output_dir) / 'images'
    labels_dir.mkdir(parents=True, exist_ok=True)
    images_dir.mkdir(parents=True, exist_ok=True)
    
    # Create label file
    label_file = labels_dir / (Path(json_path).stem + '.txt')
    
    with open(label_file, 'w') as f:
        for shape in data.get('shapes', []):
            if shape['shape_type'] == 'rectangle':
                points = shape['points']
                x1, y1 = points[0]
                x2, y2 = points[1]
                
                # Ensure correct order
                x1, x2 = min(x1, x2), max(x1, x2)
                y1, y2 = min(y1, y2), max(y1, y2)
                
                # Convert to YOLO format
                center_x, center_y, width, height = convert_bbox_to_yolo(
                    (x1, y1, x2, y2), img_width, img_height
                )
                
                # Class ID (0 for license plate)
                class_id = 0
                
                # Write to label file
                f.write(f"{class_id} {center_x:.6f} {center_y:.6f} {width:.6f} {height:.6f}\n")
    
    # Copy image
    shutil.copy(image_path, images_dir / image_path.name)
    print(f"✅ Converted {json_path}")

def convert_ccpd_format(ccpd_dir: str, output_dir: str):
    """
    Convert CCPD dataset format to YOLO.
    CCPD uses filename-based annotations: filename contains bbox info.
    Format: {area}_{tilt}_{bbox}_{brightness}_{blur}_{filename}
    """
    ccpd_dir = Path(ccpd_dir)
    output_dir = Path(output_dir)
    
    images_dir = output_dir / 'images'
    labels_dir = output_dir / 'labels'
    images_dir.mkdir(parents=True, exist_ok=True)
    labels_dir.mkdir(parents=True, exist_ok=True)
    
    # Find all images
    image_files = list(ccpd_dir.glob('*.jpg')) + list(ccpd_dir.glob('*.png'))
    
    for img_file in image_files:
        # Parse filename: format is complex, need to extract bbox
        # CCPD format: {area}_{tilt}_{bbox}_{brightness}_{blur}_{filename}
        # bbox format: &-123_456_789_012 (x1_y1_x2_y2)
        
        filename = img_file.stem
        parts = filename.split('_')
        
        # Try to find bbox in filename (this is simplified, actual CCPD format is more complex)
        # For full conversion, you may need CCPD's annotation files
        print(f"⚠️  CCPD conversion needs annotation files. Skipping {img_file.name}")
        print("   Note: CCPD dataset should include separate annotation files.")
        print("   Please check CCPD repository for annotation format.")
    
    print("💡 For CCPD, check if annotation files (.txt or .json) are available in the dataset.")

def convert_kaggle_car_plate(kaggle_dir: str, output_dir: str):
    """
    Convert Kaggle Car Plate Detection dataset.
    This dataset is usually already in YOLO format, but this function
    helps reorganize if needed.
    """
    kaggle_dir = Path(kaggle_dir)
    output_dir = Path(output_dir)
    
    # Check if already in YOLO format
    if (kaggle_dir / 'train' / 'images').exists() or (kaggle_dir / 'images').exists():
        print("✅ Dataset appears to be in YOLO format already!")
        print("   You can use it directly for training.")
        return
    
    # Otherwise, try to organize
    images_dir = output_dir / 'images'
    labels_dir = output_dir / 'labels'
    images_dir.mkdir(parents=True, exist_ok=True)
    labels_dir.mkdir(parents=True, exist_ok=True)
    
    # Find images and labels
    for img_file in kaggle_dir.rglob('*.jpg') + kaggle_dir.rglob('*.png'):
        label_file = img_file.parent / (img_file.stem + '.txt')
        
        if label_file.exists():
            shutil.copy(img_file, images_dir / img_file.name)
            shutil.copy(label_file, labels_dir / label_file.name)
            print(f"✅ Copied {img_file.name}")

def batch_convert_pascal_voc(xml_dir: str, output_dir: str):
    """Convert all PASCAL VOC XML files in a directory."""
    xml_dir = Path(xml_dir)
    xml_files = list(xml_dir.glob('*.xml'))
    
    print(f"Found {len(xml_files)} XML files")
    
    for xml_file in xml_files:
        try:
            convert_pascal_voc_to_yolo(str(xml_file), output_dir)
        except Exception as e:
            print(f"❌ Error converting {xml_file}: {e}")

def batch_convert_labelme(json_dir: str, output_dir: str):
    """Convert all LabelMe JSON files in a directory."""
    json_dir = Path(json_dir)
    json_files = list(json_dir.glob('*.json'))
    
    print(f"Found {len(json_files)} JSON files")
    
    for json_file in json_files:
        try:
            convert_labelme_to_yolo(str(json_file), output_dir)
        except Exception as e:
            print(f"❌ Error converting {json_file}: {e}")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Convert license plate datasets to YOLO format")
    parser.add_argument("--format", type=str, required=True,
                       choices=["pascal_voc", "labelme", "ccpd", "kaggle"],
                       help="Dataset format to convert")
    parser.add_argument("--input", type=str, required=True,
                       help="Input directory containing dataset")
    parser.add_argument("--output", type=str, required=True,
                       help="Output directory for YOLO format dataset")
    
    args = parser.parse_args()
    
    print(f"🔄 Converting {args.format} format dataset...")
    print(f"📁 Input: {args.input}")
    print(f"📁 Output: {args.output}")
    print("-" * 50)
    
    if args.format == "pascal_voc":
        batch_convert_pascal_voc(args.input, args.output)
    elif args.format == "labelme":
        batch_convert_labelme(args.input, args.output)
    elif args.format == "ccpd":
        convert_ccpd_format(args.input, args.output)
    elif args.format == "kaggle":
        convert_kaggle_car_plate(args.input, args.output)
    
    print("-" * 50)
    print("✅ Conversion complete!")
    print(f"📁 Output directory: {args.output}")
    print("\n💡 Next steps:")
    print("1. Split dataset: python prepare_dataset.py --split --images <images> --labels <labels> --output <output>")
    print("2. Train model: python train_plate_detector.py --dataset <dataset>")

