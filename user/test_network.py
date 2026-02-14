import cv2

url = "tcp://10.0.0.76:8888"

cap = cv2.VideoCapture(url, cv2.CAP_FFMPEG)

# Kill internal buffering
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    cv2.imshow("Low Latency MJPEG", frame)
    if cv2.waitKey(1) == 27:
        break
