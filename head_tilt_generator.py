#!/usr/bin/env python3
"""
Advanced Face Head-Tilting Generator for Face Verification
Simulates realistic head tilting movements from the neck (not face center rotation)
"""

import cv2
import numpy as np
from PIL import Image
import argparse
from pathlib import Path
import sys
import math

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

def apply_head_tilt_transformation(image, face_bounds, direction, tilt_angle_degrees, tilt_strength=0.7):
    """
    Apply realistic head tilting transformation from the neck area.

    Args:
        image: Input image array
        face_bounds: Face bounding box (x, y, w, h)
        direction: 'left', 'right', 'up', 'down'
        tilt_angle_degrees: Maximum tilt angle
        tilt_strength: How pronounced the tilt effect is (0-1)

    Returns:
        Transformed image
    """
    h, w = image.shape[:2]
    x, y, fw, fh = face_bounds

    # Calculate neck pivot point (bottom center of face, slightly below chin)
    neck_pivot_x = x + fw // 2
    neck_pivot_y = y + int(fh * 0.85)  # 85% down the face height (near chin)

    # Adjust tilt angle based on direction and strength
    if direction in ['left', 'right']:
        # Horizontal tilting (head turns left/right)
        tilt_angle = tilt_angle_degrees * tilt_strength
        if direction == 'left':
            tilt_angle = -tilt_angle
        # For horizontal, we use rotation around neck pivot
        rotation_angle = tilt_angle
        scale = 1.0
    else:
        # Vertical tilting (head tilts up/down) - more complex
        tilt_angle = tilt_angle_degrees * tilt_strength
        if direction == 'up':
            tilt_angle = -tilt_angle

        # For vertical tilting, combine rotation with slight perspective
        rotation_angle = tilt_angle * 0.5  # Less rotation for vertical
        scale = 1.0 + (abs(tilt_angle) * 0.002)  # Slight scaling effect

    # Create transformation matrix
    if direction in ['left', 'right']:
        # Pure rotation for horizontal movements
        rotation_matrix = cv2.getRotationMatrix2D(
            (float(neck_pivot_x), float(neck_pivot_y)),
            float(rotation_angle),
            scale
        )
        transformed = cv2.warpAffine(image, rotation_matrix, (w, h),
                                   borderMode=cv2.BORDER_REFLECT,
                                   flags=cv2.INTER_LINEAR)
    else:
        # For vertical movements, add perspective effect
        transformed = apply_perspective_tilt(image, neck_pivot_x, neck_pivot_y,
                                           tilt_angle, direction)

    return transformed

def apply_perspective_tilt(image, pivot_x, pivot_y, tilt_angle, direction):
    """
    Apply perspective transformation for more realistic vertical head tilting.
    """
    h, w = image.shape[:2]

    # Define perspective transformation points
    tilt_factor = abs(tilt_angle) / 30.0  # Normalize to 30 degrees

    if direction == 'up':
        # Head tilting up - compress top, expand bottom slightly
        src_points = np.float32([
            [0, 0], [w, 0], [0, h], [w, h]
        ])
        dst_points = np.float32([
            [w * tilt_factor * 0.1, h * tilt_factor * 0.05],  # Top-left moves down slightly
            [w - w * tilt_factor * 0.1, h * tilt_factor * 0.05],  # Top-right moves down slightly
            [0, h], [w, h]  # Bottom stays relatively stable
        ])
    else:  # down
        # Head tilting down - compress bottom, expand top slightly
        src_points = np.float32([
            [0, 0], [w, 0], [0, h], [w, h]
        ])
        dst_points = np.float32([
            [0, 0], [w, 0],  # Top stays stable
            [w * tilt_factor * 0.1, h - h * tilt_factor * 0.05],  # Bottom-left moves up slightly
            [w - w * tilt_factor * 0.1, h - h * tilt_factor * 0.05]   # Bottom-right moves up slightly
        ])

    # Get perspective transformation matrix
    perspective_matrix = cv2.getPerspectiveTransform(src_points, dst_points)

    # Apply perspective transformation
    transformed = cv2.warpPerspective(image, perspective_matrix, (w, h),
                                    borderMode=cv2.BORDER_REFLECT,
                                    flags=cv2.INTER_LINEAR)

    return transformed

def create_realistic_head_tilt_frames(image_path, num_frames_per_direction=15, max_tilt_degrees=20):
    """
    Create video frames with realistic head tilting from neck.
    Sequence: center → left → center → right → center → up → center → down → center

    Args:
        image_path: Path to face image
        num_frames_per_direction: Frames for each direction transition
        max_tilt_degrees: Maximum tilt angle in degrees

    Returns:
        List of frames
    """
    img = Image.open(image_path).convert('RGB')
    img_array = np.array(img)
    h, w = img_array.shape[:2]

    # Detect face
    face_bounds = detect_face_bounds(str(image_path))

    frames = []

    # Define tilt sequence: center → left → center → right → center → up → center → down → center
    sequence = [
        ('center', 0),      # Start at center
        ('left', -max_tilt_degrees),  # Head tilts left
        ('center', 0),      # Back to center
        ('right', max_tilt_degrees), # Head tilts right
        ('center', 0),      # Back to center
        ('up', -max_tilt_degrees),   # Head tilts up
        ('center', 0),      # Back to center
        ('down', max_tilt_degrees),  # Head tilts down
        ('center', 0),      # Back to center
    ]

    for direction, target_angle in sequence:
        print(f"  Creating '{direction}' head tilt sequence...")

        # Create smooth transition frames
        for frame_idx in range(num_frames_per_direction):
            # Calculate current tilt angle (smooth interpolation)
            if frame_idx == 0 and direction == 'center':
                # First center frame - no tilt
                angle = 0
            else:
                # Smooth transition to target angle
                progress = frame_idx / (num_frames_per_direction - 1)
                angle = target_angle * progress

            if direction == 'center':
                # No transformation for center
                frame = img_array.copy()
            else:
                # Apply head tilting transformation
                frame = apply_head_tilt_transformation(
                    img_array.copy(), face_bounds, direction, abs(angle)
                )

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

def generate_head_tilt_videos(image_path, output_dir=None, fps=24, num_frames_per_direction=15,
                            max_tilt=20):
    """
    Generate head tilting video with realistic neck-based movements.

    Args:
        image_path: Path to input face image
        output_dir: Directory to save videos (default: same as image)
        fps: Frames per second for videos
        num_frames_per_direction: Frames for each direction transition
        max_tilt: Maximum tilt angle in degrees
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
        print("Proceeding with head tilt generation anyway...")

    print("\nGenerating realistic head tilting sequence...")

    # Create comprehensive head tilting sequence
    frames = create_realistic_head_tilt_frames(
        str(image_path),
        num_frames_per_direction=num_frames_per_direction,
        max_tilt_degrees=max_tilt
    )

    output_path = output_dir / "head_tilt_verification.mp4"
    save_video(frames, str(output_path), fps=fps)

    # Calculate total duration
    total_frames = len(frames)
    duration = total_frames / fps
    print(f"✓ Head tilt video: {total_frames} frames, {duration:.1f} seconds")

    print("\n✅ Realistic head tilting sequence generated!")
    print(f"Output: {output_path}")
    return output_dir

def main():
    parser = argparse.ArgumentParser(
        description="Generate realistic head tilting video for face verification"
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
        "--max-tilt",
        type=int,
        default=20,
        help="Maximum tilt angle in degrees (default: 20)"
    )

    args = parser.parse_args()

    try:
        generate_head_tilt_videos(
            args.image_path,
            output_dir=args.output,
            fps=args.fps,
            num_frames_per_direction=args.frames_per_direction,
            max_tilt=args.max_tilt
        )
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()