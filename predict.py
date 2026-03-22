from ultralytics import YOLO

# Load your model
model = YOLO("runs/detect/road_hazard_v1/weights/best.pt")

# Path to your 4K video
source_path = "test.mp4"

# FIX: Added stream=True and removed show=True to save memory
# We will save the video and watch it after it's finished.
results = model.predict(
    source=source_path, 
    save=True,          # Saves the output to runs/detect/predict/
    show=False,         # Disable live preview to stop the memory crash
    conf=0.3, 
    device=0,           # Use your RTX 2050
    stream=True,        # 🔥 CRITICAL: Processes one frame at a time (Generator mode)
    imgsz=640           # Keeps inference fast
)

# Since we used stream=True, we need to iterate through the results to trigger the saving
print("Processing video... Please wait.")
for r in results:
    pass 

print("Done! You can find the output video in: runs/detect/predict/")
