from ultralytics import YOLO

print("Loading YOLO model...")

model = YOLO("yolov8n.pt")

CLASS_NAMES = model.names

print("YOLO model loaded successfully.")