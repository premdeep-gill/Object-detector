import time
start_time = time.perf_counter()
import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0)

while True:
    ok, frame = cap.read()




















end_time = time.perf_counter()
time_elapsed_seconds = end_time - start_time
time_elapsed_ms = time_elapsed_seconds * 1000
hz = 1 / (end_time - start_time)

print(f"This is the time elapsed (ms): {time_elapsed_ms:2f}")
print(f"This is the Hz: {hz:.2}")