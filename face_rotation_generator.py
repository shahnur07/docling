#!/usr/bin/env python3
"""
Enhanced Face Movement Video Generator for Face Verification
Creates realistic face rotations: center → left → center → right → center → up → center → down → center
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

def create_realistic_face_rotation_frames(image_path, num_frames_per_direction=15, max_rotation_degrees=25):
    """
    Create video frames with realistic face rotation effect.
    Sequence: center → left → center → right → center → up → center → down → center

    Args:
        image_path: Path to face image
        num_frames_per_direction: Frames for each direction transition
        max_rotation_degrees: Maximum rotation angle in degrees

    Returns:
        List of frames
    """
    img = Image.open(image_path).convert('RGB')
    img_array = np.array(img)
    h, w = img_array.shape[:2]

    # Detect face
    face_bounds = detect_face_bounds(str(image_path))
    x, y, fw, fh = face_bounds

    # Calculate face center
    face_center_x = x + fw // 2
    face_center_y = y + fh // 2

    frames = []

    # Define rotation sequence: center → left → center → right → center → up → center → down → center
    sequence = [
        ('center', 0),      # Start at center
        ('left', -max_rotation_degrees),  # Turn left
        ('center', 0),      # Back to center
        ('right', max_rotation_degrees), # Turn right
        ('center', 0),      # Back to center
        ('up', -max_rotation_degrees),   # Look up
        ('center', 0),      # Back to center
        ('down', max_rotation_degrees),  # Look down
        ('center', 0),      # Back to center
    ]

    for direction, target_angle in sequence:
        print(f"  Creating '{direction}' sequence...")

        # Create smooth transition frames
        for frame_idx in range(num_frames_per_direction):
            # Calculate current rotation angle (smooth interpolation)
            if frame_idx == 0 and direction == 'center':
                # First center frame - no rotation
                angle = 0
            else:
                # Smooth transition to target angle
                progress = frame_idx / (num_frames_per_direction - 1)
                angle = target_angle * progress

            # Apply rotation transformation
            frame = apply_face_rotation(img_array.copy(), face_center_x, face_center_y, angle)
            frames.append(frame)

    return frames

def apply_face_rotation(image, center_x, center_y, angle_degrees):
    """
    Apply rotation transformation centered on the face.

    Args:
        image: Input image array
        center_x, center_y: Rotation center coordinates
        angle_degrees: Rotation angle in degrees

    Returns:
        Rotated image
    """
    h, w = image.shape[:2]

    # Create rotation matrix
    center_point = (float(center_x), float(center_y))
    angle_float = float(angle_degrees)
    scale = 1.0
    rotation_matrix = cv2.getRotationMatrix2D(center_point, angle_float, scale)

    # Apply rotation
    rotated = cv2.warpAffine(image, rotation_matrix, (w, h),
                           borderMode=cv2.BORDER_REFLECT,
                           flags=cv2.INTER_LINEAR)

    return rotated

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

def generate_face_movement_videos(image_path, output_dir=None, fps=24, num_frames_per_direction=15,
                                max_rotation=25):
    """
    Generate face movement video with realistic rotations.

    Args:
        image_path: Path to input face image
        output_dir: Directory to save videos (default: same as image)
        fps: Frames per second for videos
        num_frames_per_direction: Frames for each direction transition
        max_rotation: Maximum rotation angle in degrees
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

    print("\nGenerating face verification sequence...")

    # Create comprehensive sequence with realistic rotations
    frames = create_realistic_face_rotation_frames(
        str(image_path),
        num_frames_per_direction=num_frames_per_direction,
        max_rotation_degrees=max_rotation
    )

    output_path = output_dir / "face_verification_sequence.mp4"
    save_video(frames, str(output_path), fps=fps)

    # Calculate total duration
    total_frames = len(frames)
    duration = total_frames / fps
    print(f"✓ Sequence video: {total_frames} frames, {duration:.1f} seconds")

    print("\n✅ Face verification sequence generated!")
    print(f"Output: {output_path}")
    return output_dir

def main():
    parser = argparse.ArgumentParser(
        description="Generate realistic face movement video for face verification"
    )
    parser.add_argument(
        "image_path",
        help="Path to input face image"
    )
    parser.add_argument(
        "-o", "--output",
        help="Output directory for video (default: same as input image)",
        default=None
    )
    parser.add_argument(
        "-f", "--fps",
        type=int,
        default=24,
        help="Frames per second (default: 24)"
    )
    parser.add_argument(
        "-n", "--frames-per-direction",
        type=int,
        default=15,
        help="Frames for each direction transition (default: 15)"
    )
    parser.add_argument(
        "--max-rotation",
        type=int,
        default=25,
        help="Maximum rotation angle in degrees (default: 25)"
    )

    args = parser.parse_args()

    try:
        generate_face_movement_videos(
            args.image_path,
            output_dir=args.output,
            fps=args.fps,
            num_frames_per_direction=args.frames_per_direction,
            max_rotation=args.max_rotation
        )
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()