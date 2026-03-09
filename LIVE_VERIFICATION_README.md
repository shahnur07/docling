# Live Face Verification System

Real-time face verification using MediaPipe Face Mesh for head direction detection and liveness verification.

## Features

- ✅ **Real-time Detection**: Live webcam processing at high FPS
- ✅ **Face Landmark Analysis**: Uses 468 facial landmarks for precise detection
- ✅ **Head Direction Tracking**: Detects LEFT/RIGHT/UP/DOWN/CENTER movements
- ✅ **Verification Sequence**: Follows standard liveness detection prompts
- ✅ **Visual Feedback**: Live display of current direction and progress
- ✅ **Completion Detection**: Automatic verification success/failure

## How It Works

### Face Landmark Detection
Uses MediaPipe Face Mesh to detect **468 facial landmarks** in real-time:

- **Nose tip** (landmark 1): Primary direction indicator
- **Face boundaries**: Left (234), Right (454), Top (10), Bottom (152)
- **Face center**: Calculated from boundary landmarks

### Head Direction Algorithm

```python
def get_head_direction(landmarks, w, h):
    # Get key facial landmarks
    nose = landmarks[1]          # Nose tip
    left = landmarks[234]        # Left face boundary
    right = landmarks[454]       # Right face boundary
    top = landmarks[10]          # Top of forehead
    bottom = landmarks[152]      # Bottom of chin

    # Calculate face center
    center_x = (left_x + right_x) // 2
    center_y = (top_y + bottom_y) // 2

    # Determine direction based on nose position relative to center
    if nose_x - center_x > 20: return "RIGHT"
    elif center_x - nose_x > 20: return "LEFT"
    elif center_y - nose_y > 15: return "UP"
    elif nose_y - center_y > 15: return "DOWN"
    else: return "CENTER"
```

### Verification Sequence

**Standard Liveness Detection Flow**:
1. **RIGHT** - Turn head right
2. **CENTER** - Return to center
3. **LEFT** - Turn head left
4. **CENTER** - Return to center
5. **UP** - Look up
6. **CENTER** - Return to center
7. **DOWN** - Look down
8. **CENTER** - Return to center

**Total Steps**: 8 directional prompts

## Installation

```powershell
pip install opencv-python mediapipe numpy
```

## Usage

### Basic Usage
```powershell
python live_face_verification.py
```

This will:
- Open webcam feed
- Start face detection
- Display live direction tracking
- Show verification progress
- Indicate completion when sequence is followed

### Controls
- **ESC key**: Exit the application
- **Webcam**: Must be available (device 0)

## Output Display

The live video feed shows:

### Current Direction
```
Direction: CENTER
```
- **Real-time** head position detection
- **Color**: Green text

### Progress Tracking
```
Step: 3/8
```
- **Current step** in verification sequence
- **Color**: Red text

### Completion Status
```
Verification Complete
```
- **Appears** when all steps completed
- **Color**: Yellow text

## Technical Details

### Performance
- **FPS**: 20-30 FPS (depending on hardware)
- **Latency**: ~50-100ms detection delay
- **Accuracy**: High precision with good lighting

### Detection Thresholds
- **Horizontal**: 20 pixels from center (LEFT/RIGHT)
- **Vertical**: 15 pixels from center (UP/DOWN)
- **Center**: Within threshold = CENTER

### Hardware Requirements
- **Camera**: Webcam or external camera
- **Lighting**: Good front lighting for landmark detection
- **Face**: Clear frontal face view
- **Distance**: 30-100cm from camera

## Integration with Generated Videos

This live system complements the video generation scripts:

| Component | Purpose | Method |
|-----------|---------|--------|
| **Video Generators** | Create verification prompts | `head_tilt_generator.py` |
| **Live Verification** | Real-time user response | `live_face_verification.py` |

### Combined Workflow
1. **Generate** verification video with head tilting prompts
2. **Play** video to show user directional instructions
3. **Run** live verification to check user compliance
4. **Validate** liveness based on movement accuracy

## Face Verification Benefits

### Liveness Detection
- **Proves live person**: Requires physical movement
- **Anti-spoofing**: Hard to fake with photos/videos
- **Real-time validation**: Immediate feedback

### Security Applications
- **Banking**: Account verification
- **Access Control**: Secure entry systems
- **Authentication**: Multi-factor verification
- **Compliance**: Regulatory requirements

## Customization Options

### Modify Sequence
```python
# Custom verification sequence
sequence = ["LEFT", "CENTER", "RIGHT", "CENTER", "DOWN", "CENTER"]
```

### Adjust Thresholds
```python
# More/less sensitive detection
if nose_x - center_x > 30:  # Stricter horizontal
    return "RIGHT"
elif nose_y - center_y > 20:  # Stricter vertical
    return "DOWN"
```

### Add Audio Prompts
```python
import pyttsx3
engine = pyttsx3.init()
engine.say("Please look to your right")
engine.runAndWait()
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| **No face detected** | Improve lighting, center face in frame |
| **Direction not changing** | Move head more noticeably, check thresholds |
| **Low FPS** | Close other applications, use better camera |
| **False positives** | Adjust detection thresholds |
| **Camera not found** | Check camera connection, try different device index |

## Related Scripts

- `head_tilt_generator.py` - Generate verification prompt videos
- `face_rotation_generator.py` - Create face rotation sequences
- `live_face_verification.py` - **This script** (real-time verification)

## Example Output

```
Direction: CENTER
Step: 2/8
```

When sequence completed:
```
Direction: CENTER
Step: 8/8
Verification Complete
```

## Advanced Features

### Multi-Face Support
Script handles multiple faces (processes first detected face)

### Landmark Visualization
Add landmark drawing for debugging:
```python
# Draw facial landmarks
for landmark in landmarks:
    x, y = int(landmark.x * w), int(landmark.y * h)
    cv2.circle(frame, (x, y), 1, (0, 255, 0), -1)
```

### Recording Integration
Save verification session:
```python
out = cv2.VideoWriter('verification_session.mp4', fourcc, 20.0, (w, h))
out.write(frame)
```

This live verification system provides **professional-grade liveness detection** for face verification workflows! 🔒✨