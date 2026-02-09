from ultralytics import YOLO
import cv2
import time
import os

model = YOLO("model.pt")
cap = cv2.VideoCapture(0)

last_spoken_label = ""
last_spoken_time = 0
cooldown = 4.5

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)

    results = model(frame, conf=0.5)

    annotated = results[0].plot()
    cv2.imshow("Detection", annotated)

    boxes = results[0].boxes

    if boxes is not None and len(boxes) > 0:
        confs = boxes.conf.cpu().numpy()
        best_idx = confs.argmax()

        cls = int(boxes.cls[best_idx])
        label = model.names[cls]

        now = time.time()

        # Speak only if new object OR cooldown passed
        if label != last_spoken_label or (now - last_spoken_time > cooldown):
            message = f"{label} ahead"
            os.system(f'say "{message}"')

            last_spoken_label = label
            last_spoken_time = now

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()