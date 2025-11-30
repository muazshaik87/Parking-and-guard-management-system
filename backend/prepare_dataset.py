"""
Dataset Preparation Script for License Plate Detection

This script helps prepare your license plate images for YOLOv8 training.
It converts images and annotations to YOLO format.
"""

import os
import shutil
from pathlib import Path
import json
from typing import List, Tuple

def create_yolo_structure(dataset_root: str):
    """
    Create YOLO dataset directory structure.
    
    Structure:
    dataset/
    ├── train/
    │   ├── images/
    │   └── labels/
    ├── val/
    │   ├── images/
    │   └── labels/
    └── test/
        ├── images/
        └── labels/
    """
    dataset_root = Path(dataset_root)
    
    for split in ['train', 'val', 'test']:
        (dataset_root / split / 'images').mkdir(parents=True, exist_ok=True)
        (dataset_root / split / 'labels').mkdir(parents=True, exist_ok=True)
    
    print(f"✅ Created YOLO dataset structure at {dataset_root}")

def convert_bbox_to_yolo(
    bbox: Tuple[int, int, int, int],  # (x1, y1, x2, y2) in pixels
    img_width: int,
    img_height: int
) -> Tuple[float, float, float, float]:
    """
    Convert bounding box from absolute coordinates to YOLO format.
    
    YOLO format: (center_x, center_y, width, height) normalized to [0, 1]
    
    Args:
        bbox: (x1, y1, x2, y2) in pixels
        img_width: Image width in pixels
        img_height: Image height in pixels
    
    Returns:
        (center_x, center_y, width, height) normalized
    """
    x1, y1, x2, y2 = bbox
    
    # Calculate center and dimensions
    center_x = (x1 + x2) / 2.0 / img_width
    center_y = (y1 + y2) / 2.0 / img_height
    width = (x2 - x1) / img_width
    height = (y2 - y1) / img_height
    
    return (center_x, center_y, width, height)

def convert_yolo_to_bbox(
    yolo_bbox: Tuple[float, float, float, float],
    img_width: int,
    img_height: int
) -> Tuple[int, int, int, int]:
    """
    Convert YOLO format bbox to absolute coordinates.
    
    Args:
        yolo_bbox: (center_x, center_y, width, height) normalized
        img_width: Image width in pixels
        img_height: Image height in pixels
    
    Returns:
        (x1, y1, x2, y2) in pixels
    """
    center_x, center_y, width, height = yolo_bbox
    
    x1 = int((center_x - width / 2) * img_width)
    y1 = int((center_y - height / 2) * img_height)
    x2 = int((center_x + width / 2) * img_width)
    y2 = int((center_y + height / 2) * img_height)
    
    return (x1, y1, x2, y2)

def convert_labelme_to_yolo(labelme_json_path: str, output_dir: str):
    """
    Convert LabelMe JSON annotations to YOLO format.
    
    LabelMe format: JSON with shapes containing points
    YOLO format: .txt file with one line per object: class_id center_x center_y width height
    """
    import json
    from PIL import Image
    
    with open(labelme_json_path, 'r') as f:
        data = json.load(f)
    
    image_path = Path(data['imagePath'])
    img = Image.open(image_path)
    img_width, img_height = img.size
    
    # Create label file
    label_file = Path(output_dir) / 'labels' / (image_path.stem + '.txt')
    
    with open(label_file, 'w') as f:
        for shape in data['shapes']:
            if shape['shape_type'] == 'rectangle':
                # LabelMe rectangle: [[x1, y1], [x2, y2]]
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
                
                # Class ID (0 for license plate, since we only have one class)
                class_id = 0
                
                # Write to label file
                f.write(f"{class_id} {center_x:.6f} {center_y:.6f} {width:.6f} {height:.6f}\n")
    
    # Copy image
    image_output = Path(output_dir) / 'images' / image_path.name
    shutil.copy(image_path, image_output)
    
    print(f"✅ Converted {labelme_json_path} -> {label_file}")

def split_dataset(
    images_dir: str,
    labels_dir: str,
    output_dir: str,
    train_ratio: float = 0.7,
    val_ratio: float = 0.2,
    test_ratio: float = 0.1
):
    """
    Split dataset into train/val/test sets.
    
    Args:
        images_dir: Directory containing images
        labels_dir: Directory containing labels (same names as images)
        output_dir: Output directory for split dataset
        train_ratio: Ratio for training set
        val_ratio: Ratio for validation set
        test_ratio: Ratio for test set
    """
    import random
    
    images_dir = Path(images_dir)
    labels_dir = Path(labels_dir)
    output_dir = Path(output_dir)
    
    # Get all image files
    image_files = list(images_dir.glob('*.jpg')) + list(images_dir.glob('*.png'))
    random.shuffle(image_files)
    
    total = len(image_files)
    train_count = int(total * train_ratio)
    val_count = int(total * val_ratio)
    
    splits = {
        'train': image_files[:train_count],
        'val': image_files[train_count:train_count + val_count],
        'test': image_files[train_count + val_count:]
    }
    
    # Copy files to respective directories
    for split_name, files in splits.items():
        split_dir = output_dir / split_name
        (split_dir / 'images').mkdir(parents=True, exist_ok=True)
        (split_dir / 'labels').mkdir(parents=True, exist_ok=True)
        
        for img_file in files:
            # Copy image
            shutil.copy(img_file, split_dir / 'images' / img_file.name)
            
            # Copy corresponding label
            label_file = labels_dir / (img_file.stem + '.txt')
            if label_file.exists():
                shutil.copy(label_file, split_dir / 'labels' / label_file.name)
            else:
                print(f"⚠️  Warning: No label file found for {img_file.name}")
    
    print(f"✅ Split dataset:")
    print(f"   Train: {len(splits['train'])} images")
    print(f"   Val: {len(splits['val'])} images")
    print(f"   Test: {len(splits['test'])} images")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Prepare dataset for YOLOv8 training")
    parser.add_argument("--create-structure", type=str, help="Create dataset structure at path")
    parser.add_argument("--convert-labelme", type=str, help="Convert LabelMe JSON files (directory)")
    parser.add_argument("--split", action="store_true", help="Split dataset into train/val/test")
    parser.add_argument("--images", type=str, help="Images directory")
    parser.add_argument("--labels", type=str, help="Labels directory")
    parser.add_argument("--output", type=str, help="Output directory")
    
    args = parser.parse_args()
    
    if args.create_structure:
        create_yolo_structure(args.create_structure)
    
    if args.convert_labelme:
        # Convert all LabelMe JSON files in directory
        labelme_dir = Path(args.convert_labelme)
        for json_file in labelme_dir.glob('*.json'):
            convert_labelme_to_yolo(str(json_file), args.output or labelme_dir.parent)
    
    if args.split:
        if not args.images or not args.labels or not args.output:
            print("❌ Error: --images, --labels, and --output required for splitting")
        else:
            split_dataset(args.images, args.labels, args.output)

