import cv2
import numpy as np

# ---------- CHANGE VIDEO PATH ----------
video_path = "videos/video2.mp4"

cap = cv2.VideoCapture(video_path)

# read first two frames
ret, frame1 = cap.read()
ret, frame2 = cap.read()

if not ret:
    print("Error reading video")
    exit()

gray1 = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)

# save frames
cv2.imwrite("frame1.jpg", frame1)
cv2.imwrite("frame2.jpg", frame2)

# calculate optical flow
flow = cv2.calcOpticalFlowFarneback(
    gray1,
    gray2,
    None,
    0.5,
    3,
    15,
    3,
    5,
    1.2,
    0
)

print("\nSample Motion Vectors\n")

h, w = gray1.shape

# choose sample pixels
points = [
    (int(w*0.3), int(h*0.3)),
    (int(w*0.5), int(h*0.5)),
    (int(w*0.7), int(h*0.7))
]

for (x, y) in points:

    dx = flow[y, x][0]
    dy = flow[y, x][1]

    new_x = x + dx
    new_y = y + dy

    print(f"Pixel ({x},{y}) moved to approx ({new_x:.2f},{new_y:.2f})")