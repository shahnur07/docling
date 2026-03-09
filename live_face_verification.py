"""Live Face Verification via Webcam

Requirements:
    pip install opencv-python mediapipe numpy

This script accesses the webcam, detects a single face using MediaPipe
Face Mesh, and tracks head direction based on facial landmarks. The user is
asked to follow a fixed movement sequence for liveness verification:

    RIGHT → CENTER → LEFT → CENTER → UP → CENTER → DOWN → CENTER

Current direction and verification step are overlaid on the video feed.
Press ESC to exit.
"""

import cv2
import mediapipe as mp
import numpy as np

# initialize MediaPipe Face Mesh for landmark tracking
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()

# open default webcam (device 0)
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("Cannot open webcam. Make sure a camera is connected.")

# expected movement sequence for liveness verification
sequence = ["RIGHT", "CENTER", "LEFT", "CENTER", "UP", "CENTER", "DOWN", "CENTER"]
step = 0  # current index in verification sequence

def get_head_direction(landmarks, w, h):
    """Estimate head direction from a set of face landmarks.

    landmarks: list of normalized landmarks returned by MediaPipe
    w, h: width and height of the image (for scaling coordinates)

    Returns one of 'LEFT', 'RIGHT', 'UP', 'DOWN', 'CENTER'.
    """
    # choose a few key landmarks: nose tip and four extreme points
    nose = landmarks[1]
    left = landmarks[234]
    right = landmarks[454]
    top = landmarks[10]
    bottom = landmarks[152]

    nose_x, nose_y = int(nose.x * w), int(nose.y * h)
    left_x = int(left.x * w)
    right_x = int(right.x * w)
    top_y = int(top.y * h)
    bottom_y = int(bottom.y * h)

    center_x = (left_x + right_x) // 2
    center_y = (top_y + bottom_y) // 2

    if nose_x - center_x > 20:
        return "RIGHT"
    elif center_x - nose_x > 20:
        return "LEFT"
    elif center_y - nose_y > 15:
        return "UP"
    elif nose_y - center_y > 15:
        return "DOWN"
    else:
        return "CENTER"


while True:
    # read frame from webcam
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame from webcam")
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:
        # only process the first detected face for simplicity
        face_landmarks = results.multi_face_landmarks[0]
        landmarks = face_landmarks.landmark

            direction = get_head_direction(landmarks, w, h)

            cv2.putText(frame, f"Direction: {direction}", (30,50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0),2)

            if step < len(sequence) and direction == sequence[step]:
                step += 1

            cv2.putText(frame, f"Step: {step}/{len(sequence)}", (30,100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0),2)

            if step == len(sequence):
                cv2.putText(frame, "Verification Complete", (30,150),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,255),2)

    # display annotated frame
    cv2.imshow("Face Verification", frame)

    # exit on ESC key
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()