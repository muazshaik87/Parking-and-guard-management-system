"""
Create a simple test video for guard detection.

This script creates a test video with a moving rectangle simulating a person.
"""

import cv2
import numpy as np
import os

def create_test_video(output_path="test_guard_video.mp4", duration_seconds=30, fps=20):
    """
    Create a test video with simulated person movement.
    
    Args:
        output_path: Path to save the video
        duration_seconds: Duration of video in seconds
        fps: Frames per second
    """
    print(f"🎬 Creating test video: {output_path}")
    print(f"   Duration: {duration_seconds} seconds")
    print(f"   FPS: {fps}")
    
    # Video properties
    width, height = 640, 480
    total_frames = duration_seconds * fps
    
    # Video codec
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    print("\n📹 Generating frames...")
    
    for i in range(total_frames):
        # Create black frame
        frame = np.zeros((height, width, 3), dtype=np.uint8)
        
        # Add some background texture
        frame[:] = (20, 20, 20)  # Dark gray background
        
        # Simulate person appearing, moving, and disappearing
        person_start_frame = total_frames // 4  # Person appears at 25%
        person_end_frame = 3 * total_frames // 4  # Person disappears at 75%
        
        if person_start_frame <= i <= person_end_frame:
            # Person is in frame - draw a rectangle (simulating person)
            progress = (i - person_start_frame) / (person_end_frame - person_start_frame)
            
            # Person moves from left to right
            x = int(50 + progress * (width - 200))
            y = 150
            
            # Draw person (rectangle representing body)
            person_width = 80
            person_height = 200
            
            # Body
            cv2.rectangle(frame, (x, y), (x + person_width, y + person_height), (200, 200, 200), -1)
            
            # Head (circle)
            head_center = (x + person_width // 2, y - 30)
            cv2.circle(frame, head_center, 25, (200, 200, 200), -1)
            
            # Add label
            cv2.putText(frame, 'Person', (x - 10, y - 50),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Add frame number
        cv2.putText(frame, f"Frame {i+1}/{total_frames}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        # Add timestamp
        time_seconds = i / fps
        cv2.putText(frame, f"Time: {time_seconds:.1f}s", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        out.write(frame)
        
        # Progress indicator
        if (i + 1) % (total_frames // 10) == 0:
            progress = ((i + 1) / total_frames) * 100
            print(f"   Progress: {progress:.0f}%")
    
    out.release()
    
    file_size = os.path.getsize(output_path) / (1024 * 1024)  # Size in MB
    print(f"\n✅ Test video created successfully!")
    print(f"   File: {output_path}")
    print(f"   Size: {file_size:.2f} MB")
    print(f"\n💡 You can now test guard detection with:")
    print(f"   python test_guard_detection.py {output_path}")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Create a test video for guard detection")
    parser.add_argument("--output", "-o", type=str, default="test_guard_video.mp4",
                       help="Output video file path")
    parser.add_argument("--duration", "-d", type=int, default=30,
                       help="Video duration in seconds")
    parser.add_argument("--fps", type=int, default=20,
                       help="Frames per second")
    
    args = parser.parse_args()
    
    create_test_video(args.output, args.duration, args.fps)

