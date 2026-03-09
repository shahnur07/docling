# Face Movement Video Generator

Generate 4 videos showing natural face movements (left, right, up, down) for face verification liveness detection.

## Features

- ✅ Detects face in input image (OpenCV Haar Cascade)
- ✅ Generates smooth movement sequences using affine transformations
- ✅ Creates 4 separate MP4 videos (left, right, up, down)
- ✅ Configurable FPS, frame count, and movement offset
- ✅ Automatic face bounds detection with validation

## Installation

Install required dependencies:

```powershell
pip install opencv-python pillow numpy
```

## Usage

### Basic Usage
```powershell
python face_movement_generator.py face.jpg
```

This generates 4 videos in the same directory as the input image:
- `face_left.mp4` - Head turning left
- `face_right.mp4` - Head turning right
- `face_up.mp4` - Head turning up
- `face_down.mp4` - Head turning down

### With Options
```powershell
# Specify output directory
python face_movement_generator.py face.jpg -o ./videos

# Custom settings
python face_movement_generator.py face.jpg -f 30 -n 60 --offset 80

# All options
python face_movement_generator.py face.jpg -o ./output -f=24 -n=30 --offset=50
```

## Command-Line Options

| Option | Default | Description |
|--------|---------|-------------|
| `image_path` | Required | Path to input face image |
| `-o, --output` | Input directory | Directory to save videos |
| `-f, --fps` | 24 | Frames per second |
| `-n, --num-frames` | 30 | Total frames per video |
| `--offset` | 50 | Maximum pixel offset for movement |

## How It Works

1. **Face Detection**: Uses OpenCV Haar Cascade to detect face bounds
2. **Movement Simulation**: Applies affine transformations to translate the face
3. **Frame Generation**: Creates smooth interpolation from center → max offset → center
4. **Video Encoding**: Encodes frames to MP4 using H.264 codec

**Movement Pattern**:
- First half: Face moves from center → max offset (0-100%)
- Second half: Face returns from max offset → center (100%-0%)

## Output

Each video file:
- Format: MP4 (H.264 codec)
- Resolution: Same as input image
- Duration: `(num_frames / fps)` seconds
- Frame count: num_frames (default 30)

**Example**: With 30 frames at 24 fps = 1.25 second video

## Requirements

- Python 3.7+
- OpenCV (cv2)
- Pillow (PIL)
- NumPy

## Use Case: Face Verification

These videos can be used for:
- **Liveness Detection**: Ensure subject is alive and responsive
- **Face Verification**: Multi-angle verification for NFC/eKYC systems
- **Anti-Spoofing**: Detect if image is a photo or real face
- **Biometric Authentication**: Enhanced security for identity verification

## Limitations

- Uses affine transformations (not realistic 3D head rotation)
- Works best with frontal face images
- Movement is interpolated translation, not true 3D rotation

## Advanced: Realistic 3D Head Rotation

For more realistic 3D head rotations, consider:
- Using `mediapipe` with 3D face mesh
- `dlib` with shape prediction + perspective transform
- `openpifpaf` for pose estimation

Example with MediaPipe (future enhancement):
```python
import mediapipe as mp
```

## Examples

```powershell
# Single face image
python face_movement_generator.py portrait.jpg

# Custom 60 FPS, more frames, larger offset
python face_movement_generator.py selfie.png -f 60 -n 60 --offset 100

# Save to specific folder
python face_movement_generator.py face.jpg -o C:/verification_videos
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "No face detected" | Ensure face is visible and frontal |
| "Could not read image" | Check file path and format (PNG, JPG supported) |
| ModuleNotFoundError | Install missing library: `pip install opencv-python` |
| Artifact/gaps in video | Increase `--offset` or `--num-frames` |
| Slow processing | Reduce `--num-frames` or use smaller input image |

## Related Scripts

- `docling_script.py` - Document extraction
- `extract_bangla_audio.py` - Audio transcription
- `youtube_transcript.py` - YouTube transcription
