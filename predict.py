import cv2
from ultralytics import YOLO

# 1. Update this path to match your actual training folder name
# If you used name="road_hazard_v1" in train.py, use that here
model = YOLO("runs/detect/road_hazard_v1/weights/best.pt")

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Failed to capture image.")
        break
    
    # 2. Add stream=True for better performance in real-time
    # Add conf=0.5 to only show confident detections
    results = model(frame, stream=True, conf=0.5)

    for r in results:
        annotated_frame = r.plot()
        cv2.imshow("Road Hazard Detection", annotated_frame)
    
    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()