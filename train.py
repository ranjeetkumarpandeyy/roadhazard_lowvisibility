from ultralytics import YOLO

if __name__ == "__main__":
    # Load the lightweight YOLOv8 nano model
    model = YOLO("yolov8n.pt")

    # Start training
    model.train(
        data="data.yaml",      # Points to your updated yaml file
        epochs=100,            # Increased to 100 for better accuracy on low-visibility details
        imgsz=640,             # Standard resolution for road safety tasks
        batch=-1,              # Auto-batch: finds the best size for your GPU memory
        device=0,              # Use 0 for GPU (NVIDIA) or "cpu"
        workers=0,             # Keep at 0 to avoid Windows multiprocessing errors
        name="road_hazard_v1", # Name of the experiment folder
        exist_ok=True,         # Overwrites the folder instead of creating "road_hazard_v2"
        plots=True             # Saves training charts (loss, mAP) in the 'runs' folder
    )