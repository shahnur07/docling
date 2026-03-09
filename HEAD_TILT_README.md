# Advanced Head Tilting Generator

Generate ultra-realistic face verification videos with natural head tilting movements from the neck, not camera movement.

## Features

- ✅ **Neck-Based Rotation**: Head tilts from the neck pivot point (not face center)
- ✅ **Realistic Movements**: Simulates actual head tilting like a person moving
- ✅ **Perspective Effects**: Vertical movements include subtle perspective distortion
- ✅ **Camera Stability**: Camera stays completely still, only head moves
- ✅ **Natural Sequence**: center → left → center → right → center → up → center → down → center

## How Head Tilting Works

**Realistic Head Movement Simulation**:

### Horizontal Tilting (Left/Right)
- **Pivot Point**: Bottom center of face (neck area)
- **Movement**: Head rotates around neck like turning to look sideways
- **Effect**: Face tilts naturally, maintaining proper proportions

### Vertical Tilting (Up/Down)
- **Pivot Point**: Same neck area
- **Movement**: Head tilts up/down with perspective correction
- **Effect**: Subtle perspective distortion makes it look 3D

### Center Position
- **No Transformation**: Face stays in original position
- **Reference Point**: All movements return to this neutral pose

## Movement Sequence

**9-Stage Verification Sequence**:

1. **Center** (1.25s) - Neutral forward position
2. **Left Tilt** (1.25s) - Head turns left 20° from neck
3. **Center** (1.25s) - Returns to neutral
4. **Right Tilt** (1.25s) - Head turns right 20° from neck
5. **Center** (1.25s) - Returns to neutral
6. **Up Tilt** (1.25s) - Head tilts up 20° with perspective
7. **Center** (1.25s) - Returns to neutral
8. **Down Tilt** (1.25s) - Head tilts down 20° with perspective
9. **Center** (1.25s) - Final neutral position

**Total**: 135 frames, ~5.6 seconds at 24 FPS

## Technical Implementation

### Pivot Point Calculation
```python
# Neck pivot (bottom center of face detection box)
neck_pivot_x = face_x + face_width // 2
neck_pivot_y = face_y + int(face_height * 0.85)  # Near chin
```

### Horizontal Rotation
- Pure rotation transformation around neck pivot
- Maintains face proportions
- Natural turning movement

### Vertical Perspective
- Combines rotation with perspective transformation
- Top/bottom compression/expansion for 3D effect
- Subtle scaling to enhance realism

## Installation

```powershell
pip install opencv-python pillow numpy
```

## Usage

### Basic Usage
```powershell
python head_tilt_generator.py your_face.jpg
```

Generates: `head_tilt_verification.mp4`

### Advanced Usage
```powershell
# Higher quality settings
python head_tilt_generator.py face.jpg -f 30 -n 20 --max-tilt 25

# Custom output location
python head_tilt_generator.py face.jpg -o ./verification
```

## Command-Line Options

| Option | Default | Description |
|--------|---------|-------------|
| `image_path` | Required | Path to input face image |
| `-o, --output` | Input directory | Directory to save video |
| `-f, --fps` | 24 | Frames per second |
| `-n, --frames-per-direction` | 15 | Frames for each transition |
| `--max-tilt` | 20 | Maximum tilt angle in degrees |

## Output

**Single comprehensive video** with realistic head movements:
- Format: MP4 (H.264)
- Sequence: 9 directional segments
- Duration: ~5.6 seconds (135 frames at 24 FPS)
- Resolution: Same as input image

## Comparison: Movement Methods

| Method | Pivot Point | Realism | Visual Effect |
|--------|-------------|---------|---------------|
| **Camera Movement** | Image center | Low | Camera pans around static face |
| **Face Rotation** | Face center | Medium | Face spins around its middle |
| **Head Tilting** | Neck pivot | **High** | Natural head tilting from neck |

## Face Verification Benefits

This advanced method provides:

- **Superior Liveness Detection**: Movements look completely natural
- **Anti-Spoofing**: Hard to replicate with photos/videos
- **Multi-Angle Verification**: Shows face from different perspectives
- **Professional Quality**: Suitable for banking/security applications

## Technical Details

- **Face Detection**: OpenCV Haar Cascade
- **Transformations**: Affine + Perspective transformations
- **Interpolation**: Smooth linear transitions
- **Border Mode**: Reflect to prevent artifacts
- **Color Space**: RGB processing, BGR output

## Examples

```powershell
# Standard verification sequence
python head_tilt_generator.py portrait.jpg

# High-quality for security systems
python head_tilt_generator.py face.jpg -f 30 -n 20 --max-tilt 25

# Quick test with subtle movements
python head_tilt_generator.py selfie.png -n 10 --max-tilt 15
```

## Integration Example

```python
import cv2

# Load head tilting verification video
cap = cv2.VideoCapture('head_tilt_verification.mp4')

# Process each frame
frame_count = 0
directions = ['center', 'left', 'center', 'right', 'center',
              'up', 'center', 'down', 'center']

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Each 15 frames = one direction
    direction_idx = frame_count // 15
    current_direction = directions[min(direction_idx, len(directions)-1)]

    # Apply your liveness detection algorithm
    # analyze_frame_for_liveness(frame, current_direction)

    frame_count += 1
```

## Related Scripts

- `face_movement_generator.py` - Basic camera movement
- `face_rotation_generator.py` - Face center rotation
- `head_tilt_generator.py` - **This script** (neck-based tilting)

## Tips for Best Results

- **Tilt Angle**: 20° provides natural movement without distortion
- **Frame Count**: 15 frames per transition gives smooth 0.6-second movements
- **Input Quality**: High-resolution, frontal face images work best
- **Lighting**: Consistent lighting prevents detection issues

The head now tilts **realistically from the neck** while the camera stays completely still! 🎭✨