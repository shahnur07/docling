# Enhanced Face Rotation Generator

Generate realistic face movement videos for face verification with proper face rotations instead of camera movement.

## Features

- ✅ **Realistic Face Rotation**: Face actually rotates around its center point
- ✅ **Natural Movement Sequence**: center → left → center → right → center → up → center → down → center
- ✅ **Smooth Transitions**: Interpolated rotation angles for fluid motion
- ✅ **Face Detection**: Automatic face center calculation using OpenCV
- ✅ **Configurable Parameters**: FPS, rotation angles, frame counts

## How It Works

**Previous Version**: Moved entire image (camera effect)
```
[face] → [   face   ] → [     face     ]  (image translation)
```

**New Version**: Rotates face around center point (realistic head movement)
```
[  face  ] → [ / face ] → [  face  ]  (face rotation)
```

## Movement Sequence

The video follows this natural verification pattern:

1. **Center** (1.25s) - Face looking forward
2. **Left** (1.25s) - Face turns left 25°
3. **Center** (1.25s) - Returns to center
4. **Right** (1.25s) - Face turns right 25°
5. **Center** (1.25s) - Returns to center
6. **Up** (1.25s) - Face looks up 25°
7. **Center** (1.25s) - Returns to center
8. **Down** (1.25s) - Face looks down 25°
9. **Center** (1.25s) - Final center position

**Total**: 135 frames, ~5.6 seconds at 24 FPS

## Installation

```powershell
pip install opencv-python pillow numpy
```

## Usage

### Basic Usage
```powershell
python face_rotation_generator.py your_face.jpg
```

Generates: `face_verification_sequence.mp4`

### With Custom Settings
```powershell
# Higher quality, larger rotation
python face_rotation_generator.py face.jpg -f 30 -n 20 --max-rotation 35

# Custom output location
python face_rotation_generator.py face.jpg -o ./verification_videos
```

## Command-Line Options

| Option | Default | Description |
|--------|---------|-------------|
| `image_path` | Required | Path to input face image |
| `-o, --output` | Input directory | Directory to save video |
| `-f, --fps` | 24 | Frames per second |
| `-n, --frames-per-direction` | 15 | Frames for each transition |
| `--max-rotation` | 25 | Maximum rotation angle in degrees |

## Output

**Single comprehensive video** with realistic face movements:
- Format: MP4 (H.264)
- Sequence: 9 directional segments
- Duration: ~5.6 seconds (135 frames at 24 FPS)
- Resolution: Same as input image

## Face Verification Use Case

This video simulates the standard **liveness detection** sequence:

1. **Subject looks forward** (baseline)
2. **Follows directional prompts** (left, right, up, down)
3. **Returns to center** between each movement
4. **Proves live subject** (not a photo/video replay)

## Technical Details

- **Face Detection**: OpenCV Haar Cascade classifier
- **Rotation Center**: Calculated from face bounding box center
- **Interpolation**: Linear interpolation between angles
- **Border Handling**: Reflect border mode prevents artifacts
- **Color Space**: RGB processing, BGR output for OpenCV

## Comparison: Translation vs Rotation

| Method | Visual Effect | Realism | Use Case |
|--------|---------------|---------|----------|
| **Translation** | Camera moves, face stays centered | Low | Simple animations |
| **Rotation** | Face turns around center point | High | Face verification |

## Examples

```powershell
# Standard verification sequence
python face_rotation_generator.py portrait.jpg

# High-quality for professional use
python face_rotation_generator.py face.jpg -f 30 -n 20 --max-rotation 30

# Quick test with smaller movements
python face_rotation_generator.py selfie.png -n 10 --max-rotation 15
```

## Integration

Use the generated video in your face verification pipeline:

```python
# Load the verification video
cap = cv2.VideoCapture('face_verification_sequence.mp4')

# Process each frame for liveness detection
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    # Apply your liveness detection algorithm
    # ...
```

## Related Scripts

- `face_movement_generator.py` - Original translation-based version
- `docling_script.py` - Document processing
- `extract_bangla_audio.py` - Audio transcription

## Tips

- **Face Angle**: 25° provides natural head turns without distortion
- **Frame Count**: 15 frames per transition gives smooth 0.6-second movements
- **FPS**: 24-30 FPS works well for verification systems
- **Input Quality**: Use high-resolution frontal face images for best results

The video is now ready for integration into your face verification system! 🎭