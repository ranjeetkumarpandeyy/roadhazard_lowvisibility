# 🚧 Road Hazard Detection in Low Visibility Conditions

[](https://www.python.org/)
[](https://github.com/ultralytics/ultralytics)
[](https://opencv.org/)
[](https://opensource.org/licenses/MIT)

## 📌 Project Overview

This project is dedicated to enhancing road safety by detecting vehicles, pedestrians, and hazards under **adverse weather conditions** and **low visibility** (Fog, Rain, Snow, and Night-time). Using the **YOLOv8 (You Only Look Once)** architecture, the model is trained to provide high-accuracy real-time detection where standard vision models often fail.

-----

## 🚀 Features

  - **Adverse Weather Support:** Optimized for fog, rain, and snow.
  - **Real-time Detection:** High-speed inference suitable for dashcams and autonomous systems.
  - **YOLOv8 Architecture:** Leveraging the latest SOTA object detection.
  - **Custom Dataset Integration:** Structured for DAWN and ExDark datasets.
  - **Comprehensive Logging:** Track training performance via Ultralytics runs.

-----

## 📂 Project Structure

```text
ROADHAZARD/
├── dataset/
│   ├── images/
│   │   ├── train/          # Training images
│   │   ├── val/            # Validation images
│   │   └── test/           # Test images
│   └── labels/
│       ├── train/          # YOLO format annotations
│       ├── val/            # YOLO format annotations
│       └── test/           # YOLO format annotations
├── venv/                   # Virtual environment
├── data.yaml               # Dataset configuration file
├── train.py                # Model training script
├── predict.py              # Static image/video prediction script
├── realtime.py             # Real-time webcam inference script
├── requirements.txt        # Project dependencies
└── README.md               # Documentation
```

-----

## 🛠️ Installation

1.  **Clone the Repository:**

    ```bash
    git clone https://github.com/ranjeetkumarpandeyy/roadhazard_lowvisibility.git
    cd roadhazard_lowvisibility
    ```

2.  **Setup Virtual Environment:**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

-----

## 📊 Dataset Configuration (`data.yaml`)

The model is configured to detect 13 distinct classes common in road environments:

```yaml
path: dataset
train: images/train
val: images/val
test: images/test

nc: 13
names: ['1', '2', '3', '4', '6', '7', '8', 'bicycle', 'bus', 'car', 'motorcycle', 'person', 'truck']
```

-----

## 🏋️ Training the Model

To start training the model on your custom dataset, run:

```python
# run train.py
python train.py
```

**Parameters used:**

  - **Model:** YOLOv8n (Nano)
  - **Image Size:** 640x640
  - **Epochs:** 100
  - **Device:** GPU (0)

-----

## 🔍 Inference & Real-time Detection

### **Real-time Webcam Detection:**

Run the following command to start detection using your primary camera:

```bash
python realtime.py
```

### **Prediction on Video/Images:**

Use `predict.py` to run the model on local files:

```python
results = model.predict(source="path/to/video.mp4", save=True, conf=0.5)
```

-----

## 📈 Performance Metrics

The model focuses on:

  - **mAP@50:** Mean Average Precision at 0.5 IoU.
  - **Inference Speed:** Measured in milliseconds per frame.
  - **Robustness:** Stability of bounding boxes in heavy fog/low light.

-----

## 🤝 Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

-----

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

-----

## 📞 Contact

**Ranjeet Kumar Pandey**

  - **GitHub:** [@ranjeetkumarpandeyy](https://www.google.com/search?q=https://github.com/ranjeetkumarpandeyy)
  - **Project Link:** [Road Hazard Low Visibility](https://www.google.com/search?q=https://github.com/ranjeetkumarpandeyy/roadhazard_lowvisibility)

-----

## 🌟 Acknowledgements

  - [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
  - [Roboflow Universe](https://universe.roboflow.com/)
  - [DAWN Dataset Researchers](https://data.mendeley.com/datasets/766ygrbt8y/3)

-----

### **Roadmap**

  - [x] Initial dataset structuring
  - [x] Basic training implementation
  - [x] Real-time inference script
  - [ ] Integration with Warning Sound API
  - [ ] Mobile application deployment
  - [ ] Support for Night-Vision thermal imaging

-----

**Note:** Ensure your hardware supports CUDA for faster training. For CPU training, set `device='cpu'` in `train.py`.

-----

### ⚠️ Disclaimer

This software is for educational and research purposes. Always maintain manual control of vehicles and do not rely solely on computer vision for safety-critical decisions.

-----

**all copyright reserved @ranjeetpandey2026**
