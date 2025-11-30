"""
Test script for guard detection in video files.

Usage:
    python test_guard_detection.py <video_path>
    
Example:
    python test_guard_detection.py test_video.mp4
    python test_guard_detection.py  # Uses webcam (camera 0)
"""

import cv2
import sys
from cv_modules.guard_monitor import GuardMonitor
from datetime import datetime

def test_guard_in_video(video_path=None, show_video=True):
    """
    Test guard detection in a video file or webcam.
    
    Args:
        video_path: Path to video file. If None, uses webcam (camera 0).
        show_video: Whether to display video with detections.
    """
    monitor = GuardMonitor()
    
    # Open video source
    if video_path:
        print(f"📹 Opening video: {video_path}")
        cap = cv2.VideoCapture(video_path)
    else:
        print("📹 Opening webcam (camera 0)")
        cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print(f"❌ Error: Could not open video source")
        return
    
    # Get video properties
    fps = int(cap.get(cv2.CAP_PROP_FPS)) or 30
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) if video_path else 0
    
    print(f"📊 Video properties:")
    print(f"   Resolution: {width}x{height}")
    print(f"   FPS: {fps}")
    if total_frames > 0:
        print(f"   Total frames: {total_frames}")
        print(f"   Duration: {total_frames/fps:.1f} seconds")
    print("\n" + "="*50)
    print("🔍 Starting detection test...")
    print("   Press 'q' to quit")
    print("="*50 + "\n")
    
    detections = 0
    frame_count = 0
    last_detection_frame = 0
    
    # Process frames
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame_count += 1
        
        # Detect person (guard)
        is_present = monitor.is_guard_present(frame, conf_threshold=0.3)
        detections_list = monitor.detect_person(frame, conf_threshold=0.3)
        
        if is_present:
            detections += 1
            last_detection_frame = frame_count
            status = "✅ DETECTED"
        else:
            status = "❌ NOT DETECTED"
        
        # Draw detections on frame
        if detections_list:
            frame = monitor.draw_detections(frame, detections_list)
        
        # Add status text
        cv2.putText(frame, f"Frame: {frame_count}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, status, (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0) if is_present else (0, 0, 255), 2)
        cv2.putText(frame, f"Detections: {detections}/{frame_count}", (10, 90),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Show frame
        if show_video:
            cv2.imshow('Guard Detection Test', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("\n⚠️  Test stopped by user")
                break
        
        # Print progress every 30 frames
        if frame_count % 30 == 0:
            detection_rate = (detections / frame_count) * 100
            print(f"Frame {frame_count}: {detections} detections ({detection_rate:.1f}%)")
    
    # Cleanup
    cap.release()
    if show_video:
        cv2.destroyAllWindows()
    
    # Print results
    print("\n" + "="*50)
    print("📊 TEST RESULTS")
    print("="*50)
    print(f"Total frames processed: {frame_count}")
    print(f"Person detections: {detections}")
    if frame_count > 0:
        detection_rate = (detections / frame_count) * 100
        print(f"Detection rate: {detection_rate:.1f}%")
        print(f"Average: 1 detection every {frame_count/detections:.1f} frames" if detections > 0 else "No detections")
    
    # Interpretation
    print("\n" + "="*50)
    print("📝 INTERPRETATION")
    print("="*50)
    if detection_rate > 70:
        print("✅ Excellent: High detection rate")
        print("   Guard monitoring should work well")
    elif detection_rate > 40:
        print("⚠️  Moderate: Medium detection rate")
        print("   May need to adjust confidence threshold or improve video quality")
    elif detection_rate > 10:
        print("⚠️  Low: Low detection rate")
        print("   Check video quality, lighting, or person visibility")
    else:
        print("❌ Poor: Very low detection rate")
        print("   Video may not be suitable or person not clearly visible")
    
    print("\n💡 Tips:")
    print("   - Lower confidence threshold (0.2) for more detections")
    print("   - Higher confidence threshold (0.5) for fewer false positives")
    print("   - Ensure person is clearly visible in video")
    print("   - Good lighting improves detection")

if __name__ == "__main__":
    # Get video path from command line or use webcam
    video_path = None
    if len(sys.argv) > 1:
        video_path = sys.argv[1]
    
    test_guard_in_video(video_path)

