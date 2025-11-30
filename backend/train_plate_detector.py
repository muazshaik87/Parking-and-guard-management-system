"""
YOLOv8 License Plate Detection Training Script

This script trains a custom YOLOv8 model on your license plate dataset.
"""

import os
import yaml
from ultralytics import YOLO
from pathlib import Path

def create_dataset_yaml(dataset_path: str, output_path: str = "dataset.yaml"):
    """
    Create YOLO dataset configuration file.
    
    Args:
        dataset_path: Path to dataset directory (should contain train/, val/, test/ folders)
        output_path: Path to save the dataset.yaml file
    """
    dataset_path = Path(dataset_path).absolute()
    
    # Create dataset.yaml
    dataset_config = {
        'path': str(dataset_path),
        'train': 'train/images',
        'val': 'val/images',
        'test': 'test/images',  # optional
        'nc': 1,  # number of classes (license plate = 1 class)
        'names': ['license_plate']  # class names
    }
    
    with open(output_path, 'w') as f:
        yaml.dump(dataset_config, f, default_flow_style=False)
    
    print(f"✅ Dataset configuration saved to {output_path}")
    return output_path

def train_model(
    dataset_yaml: str = "dataset.yaml",
    model_size: str = "n",  # n, s, m, l, x
    epochs: int = 100,
    imgsz: int = 640,
    batch: int = 16,
    device: str = "cpu",  # "cpu", "0" for GPU, "0,1" for multiple GPUs
    project: str = "runs/plate_detection",
    name: str = "train",
    resume: bool = False
):
    """
    Train YOLOv8 model on license plate dataset.
    
    Args:
        dataset_yaml: Path to dataset.yaml configuration file
        model_size: Model size (n=nano, s=small, m=medium, l=large, x=xlarge)
        epochs: Number of training epochs
        imgsz: Image size for training
        batch: Batch size
        device: Device to use (cpu, 0, 1, etc.)
        project: Project directory name
        name: Experiment name
        resume: Whether to resume from last checkpoint
    """
    print("🚀 Starting YOLOv8 License Plate Detection Training")
    print(f"📁 Dataset: {dataset_yaml}")
    print(f"📦 Model: yolov8{model_size}.pt")
    print(f"🔄 Epochs: {epochs}")
    print(f"🖼️  Image Size: {imgsz}")
    print(f"📊 Batch Size: {batch}")
    print(f"💻 Device: {device}")
    print("-" * 50)
    
    # Load pretrained model
    model_name = f"yolov8{model_size}.pt"
    print(f"📥 Loading pretrained model: {model_name}")
    model = YOLO(model_name)
    
    # Train the model
    print("🎯 Starting training...")
    results = model.train(
        data=dataset_yaml,
        epochs=epochs,
        imgsz=imgsz,
        batch=batch,
        device=device,
        project=project,
        name=name,
        resume=resume,
        # Augmentation settings for better generalization
        hsv_h=0.015,  # image HSV-Hue augmentation
        hsv_s=0.7,    # image HSV-Saturation augmentation
        hsv_v=0.4,    # image HSV-Value augmentation
        degrees=10,   # image rotation (+/- deg)
        translate=0.1,  # image translation (+/- fraction)
        scale=0.5,    # image scale (+/- gain)
        shear=2,      # image shear (+/- deg)
        perspective=0.0,  # image perspective (+/- fraction)
        flipud=0.0,   # image flip up-down (probability)
        fliplr=0.5,   # image flip left-right (probability)
        mosaic=1.0,   # image mosaic (probability)
        mixup=0.1,    # image mixup (probability)
        copy_paste=0.0,  # segment copy-paste (probability)
    )
    
    print("\n" + "=" * 50)
    print("✅ Training completed!")
    print(f"📁 Best model saved to: {results.save_dir}/weights/best.pt")
    print(f"📁 Last model saved to: {results.save_dir}/weights/last.pt")
    print("=" * 50)
    
    return results

def validate_model(model_path: str, dataset_yaml: str, imgsz: int = 640):
    """
    Validate trained model on validation set.
    
    Args:
        model_path: Path to trained model weights
        dataset_yaml: Path to dataset.yaml
        imgsz: Image size for validation
    """
    print(f"🔍 Validating model: {model_path}")
    model = YOLO(model_path)
    results = model.val(data=dataset_yaml, imgsz=imgsz)
    return results

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Train YOLOv8 License Plate Detector")
    parser.add_argument("--dataset", type=str, required=True, help="Path to dataset directory")
    parser.add_argument("--model-size", type=str, default="n", choices=["n", "s", "m", "l", "x"],
                       help="Model size: n=nano, s=small, m=medium, l=large, x=xlarge")
    parser.add_argument("--epochs", type=int, default=100, help="Number of training epochs")
    parser.add_argument("--batch", type=int, default=16, help="Batch size")
    parser.add_argument("--imgsz", type=int, default=640, help="Image size")
    parser.add_argument("--device", type=str, default="cpu", help="Device: cpu, 0, 1, etc.")
    parser.add_argument("--resume", action="store_true", help="Resume from last checkpoint")
    
    args = parser.parse_args()
    
    # Create dataset.yaml
    dataset_yaml = create_dataset_yaml(args.dataset)
    
    # Train model
    train_model(
        dataset_yaml=dataset_yaml,
        model_size=args.model_size,
        epochs=args.epochs,
        batch=args.batch,
        imgsz=args.imgsz,
        device=args.device,
        resume=args.resume
    )
    
    print("\n💡 Next steps:")
    print("1. Check training results in runs/plate_detection/train/")
    print("2. Copy best.pt to project/backend/ as custom_plate_model.pt")
    print("3. Update plate_detector.py to use custom_plate_model.pt")
    print("4. Restart the backend server")

