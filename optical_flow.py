import cv2
import numpy as np

video_path = "videos/video2.mp4"
cap = cv2.VideoCapture(video_path)

ret, frame1 = cap.read()

prev_gray = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)

hsv = np.zeros_like(frame1)
hsv[...,1] = 255

fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('output/flow_video2.avi', fourcc, 20.0,
                      (frame1.shape[1], frame1.shape[0]))

while True:

    ret, frame2 = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)

    flow = cv2.calcOpticalFlowFarneback(
        prev_gray,
        gray,
        None,
        0.5,
        3,
        15,
        3,
        5,
        1.2,
        0
    )

    mag, ang = cv2.cartToPolar(flow[...,0], flow[...,1])

    hsv[...,0] = ang * 180 / np.pi / 2
    hsv[...,2] = cv2.normalize(mag,None,0,255,cv2.NORM_MINMAX)

    rgb = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    out.write(rgb)

    cv2.imshow("Optical Flow", rgb)

    prev_gray = gray

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
out.release()
cv2.destroyAllWindows()