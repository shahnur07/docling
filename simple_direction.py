import cv2
import sys

# load cascades
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
# nose cascade often absent; we'll attempt and fallback
temp = cv2.data.haarcascades + 'haarcascade_mcs_nose.xml'
if cv2.haveImageReader(temp):
    nose_cascade = cv2.CascadeClassifier(temp)
else:
    nose_cascade = None  # will fallback to face center

if len(sys.argv) != 2:
    print('Usage: python simple_direction.py <image>')
    sys.exit(1)

img_path = sys.argv[1]
img = cv2.imread(img_path)
if img is None:
    print('Could not read image', img_path)
    sys.exit(1)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
faces = face_cascade.detectMultiScale(gray, 1.3, 5)
if len(faces) == 0:
    print('No face detected')
    sys.exit(0)

# use first face
x,y,w,h = faces[0]
face_gray = gray[y:y+h, x:x+w]
face_color = img[y:y+h, x:x+w]

if nose_cascade is not None:
    noses = nose_cascade.detectMultiScale(face_gray, 1.3, 5)
    if len(noses) == 0:
        nose_x = x + w//2
        nose_y = y + h//2
    else:
        nx,ny,nw,nh = noses[0]
        nose_x = x + nx + nw//2
        nose_y = y + ny + nh//2
else:
    # no nose cascade available, assume nose at face center
    nose_x = x + w//2
    nose_y = y + h//2

# compute center of face
center_x = x + w//2
center_y = y + h//2

# decide direction
dx = nose_x - center_x
dy = nose_y - center_y

if dx > w*0.1:
    direction = 'RIGHT'
elif dx < -w*0.1:
    direction = 'LEFT'
elif dy < -h*0.1:
    direction = 'UP'
elif dy > h*0.1:
    direction = 'DOWN'
else:
    direction = 'CENTER'

print('Detected direction:', direction)
