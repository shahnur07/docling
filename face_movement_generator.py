#!/usr/bin/env python3
"""
Face Movement Video Generator for Face Verification
Generates 4 videos showing face movements: left, right, up, down
"""

import cv2
import numpy as np
from PIL import Image
import argparse
from pathlib import Path
import sys

def detect_face_bounds(image_path):
    """Detect face bounding box using OpenCV cascade classifier."""
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Could not read image: {image_path}")
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    
    if len(faces) == 0:
        raise ValueError("No face detected in the image")
    
    # Use the largest detected face
    face = max(faces, key=lambda f: f[2] * f[3])
    return face

def create_movement_frames(image_path, num_frames=30, movement_type='left', offset_pixels=50):
    """
    Create video frames with face movement effect.
    
    Args:
        image_path: Path to face image
        num_frames: Number of frames in video
        movement_type: 'left', 'right', 'up', 'down'
        offset_pixels: Maximum pixel offset for movement
    
    Returns:
        List of frames
    """
    img = Image.open(image_path).convert('RGB')
    img_array = np.array(img)
    h, w = img_array.shape[:2]
    
    frames = []
    
    # Generate interpolated frames
    for frame_idx in range(num_frames):
        # Calculate movement progress (0 to 1 and back to 0)
        progress = frame_idx / (num_frames - 1)
        
        # Create oscillation: go to max offset then return to center
        if progress <= 0.5:
            movement_progress = progress * 2  # 0 to 1
        else:
            movement_progress = (1 - progress) * 2  # 1 to 0
        
        offset = int(offset_pixels * movement_progress)
        
        # Create the movement by translating the image
        if movement_type == 'left':
            # Move face to the left (shift right in image)
            shift_matrix = np.float32([[1, 0, offset], [0, 1, 0]])
        elif movement_type == 'right':
            # Move face to the right (shift left in image)
            shift_matrix = np.float32([[1, 0, -offset], [0, 1, 0]])
        elif movement_type == 'up':
            # Move face up (shift down in image)
            shift_matrix = np.float32([[1, 0, 0], [0, 1, offset]])
        elif movement_type == 'down':
            # Move face down (shift up in image)
            shift_matrix = np.float32([[1, 0, 0], [0, 1, -offset]])
        else:
            raise ValueError(f"Unknown movement type: {movement_type}")
        
        # Apply transformation
        frame = cv2.warpAffine(img_array, shift_matrix, (w, h), 
                              borderMode=cv2.BORDER_REFLECT)
        frames.append(frame)
    
    return frames

def save_video(frames, output_path, fps=24):
    """
    Save frames as video file.
    
    Args:
        frames: List of frames (numpy arrays)
        output_path: Path to save video
        fps: Frames per second
    """
    if not frames:
        raise ValueError("No frames to save")
    
    h, w = frames[0].shape[:2]
    
    # Initialize video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (w, h))
    
    for frame in frames:
        # Convert RGB to BGR for OpenCV
        frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        out.write(frame_bgr)
    
    out.release()
    print(f"✓ Video saved: {output_path}")

def generate_face_movement_videos(image_path, output_dir=None, fps=24, num_frames=30, offset=50):
    """
    Generate 4 face movement videos from a single face image.
    
    Args:
        image_path: Path to input face image
        output_dir: Directory to save videos (default: same as image)
        fps: Frames per second for videos
        num_frames: Number of frames per video
        offset: Maximum pixel offset for movement
    """
    image_path = Path(image_path)
    
    if not image_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")
    
    if output_dir is None:
        output_dir = image_path.parent
    else:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
    
    # Detect face to validate image
    print("Detecting face in image...")
    try:
        face_bounds = detect_face_bounds(str(image_path))
        print(f"✓ Face detected at: {face_bounds}")
    except ValueError as e:
        print(f"⚠ Face detection failed: {e}")
        print("Proceeding with movement generation anyway...")
    
    # Movement types
    movements = ['left', 'right', 'up', 'down']
    
    print("\nGenerating movement videos...")
    for movement in movements:
        print(f"\n  Generating '{movement}' movement...")
        
        # Create frames
        frames = create_movement_frames(
            str(image_path),
            num_frames=num_frames,
            movement_type=movement,
            offset_pixels=offset
        )
        
        # Save video
        output_path = output_dir / f"face_{movement}.mp4"
        save_video(frames, str(output_path), fps=fps)
    
    print("\n✅ All videos generated successfully!")
    print(f"Output directory: {output_dir}")
    return output_dir

def main():
    parser = argparse.ArgumentParser(
        description="Generate 4 face movement videos for face verification"
    )
    parser.add_argument(
        "image_path",
        help="Path to input face image"
    )
    parser.add_argument(
        "-o", "--output",
        help="Output directory for videos (default: same as input image)",
        default=None
    )
    parser.add_argument(
        "-f", "--fps",
        type=int,
        default=24,
        help="Frames per second (default: 24)"
    )
    parser.add_argument(
        "-n", "--num-frames",
        type=int,
        default=30,
        help="Number of frames per video (default: 30)"
    )
    parser.add_argument(
        "--offset",
        type=int,
        default=50,
        help="Maximum pixel offset for movement (default: 50)"
    )
    
    args = parser.parse_args()
    
    try:
        generate_face_movement_videos(
            args.image_path,
            output_dir=args.output,
            fps=args.fps,
            num_frames=args.num_frames,
            offset=args.offset
        )
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
