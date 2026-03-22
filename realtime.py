import cv2
from ultralytics import YOLO

model = YOLO("runs/detect/indian_road_model/weights/best.pt")

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    
    results = model(frame)
    annotated_frame = results[0].plot()
    
    cv2.imshow("Detection", annotated_frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()