import cv2, mediapipe as mp, numpy as np

# import face_mesh from python submodule if solutions not exposed
try:
    mp_face_mesh = mp.solutions.face_mesh
except AttributeError:
    from mediapipe.python.solutions import face_mesh as mp_face_mesh
face_mesh = mp_face_mesh.FaceMesh()

img = cv2.imread('000038.jpg')
h,w,_ = img.shape
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
res = face_mesh.process(rgb)

def get_head_direction(landmarks, w, h):
    nose = landmarks[1]
    left = landmarks[234]
    right = landmarks[454]
    top = landmarks[10]
    bottom = landmarks[152]
    nose_x = int(nose.x * w); nose_y = int(nose.y * h)
    left_x = int(left.x * w); right_x = int(right.x * w)
    top_y = int(top.y * h); bottom_y = int(bottom.y * h)
    cx = (left_x + right_x) // 2; cy = (top_y + bottom_y) // 2
    if nose_x - cx > 20: return 'RIGHT'
    if cx - nose_x > 20: return 'LEFT'
    if cy - nose_y > 15: return 'UP'
    if nose_y - cy > 15: return 'DOWN'
    return 'CENTER'

if res.multi_face_landmarks:
    l = res.multi_face_landmarks[0].landmark
    print('Detected direction:', get_head_direction(l, w, h))
else:
    print('No face landmarks found')
