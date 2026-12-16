# YOLOv8 Real-Time Webcam Object Detection
Detects objects from a webcam feed with Ultralytics YOLOv8 at 40+ FPS on a laptop with a 14th-gen Intel i9.
Optimizations tested: PyTorch (.pt), then ONNX (1.5 to 2x faster), then Intel OpenVINO, which gave the best performance and was my final choice.
Runs detection on every 3rd frame, which was still fast enough and let the frame rate go higher.
Includes an on-screen FPS counter so performance is visible live.
