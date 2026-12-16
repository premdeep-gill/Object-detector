import time
import cv2
from ultralytics import YOLO

model = YOLO("yolov8n_openvino_model/")

cap = cv2.VideoCapture(0)
duration = 20 # testing automaticaly turning off after set time
camera_start_time = time.perf_counter()

fps_list = []
frame_count = 0

while time.perf_counter() - camera_start_time < duration:
    ok, frame = cap.read()

    if frame_count % 3 == 0:
        results = model(frame, imgsz=320, verbose=False)
    frame_count += 1

    annotated_frame = results[0].plot()


    current_time = time.perf_counter()
    fps = 1 / (current_time - camera_start_time) 
    camera_start_time = current_time
    fps_list.append(fps)
    if len(fps_list) > 50:
        fps_list.pop(0)

    average_fps = sum(fps_list) / len(fps_list)

    cv2.putText(
        annotated_frame,
        f"FPS: {int(average_fps)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2,
    )

    cv2.imshow("Press Q to Quit", annotated_frame)

    if(cv2.waitKey(1) & 0xFF) == ord("q"):
        break
    
cap.release()
cv2.destroyAllWindows()



