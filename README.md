# YOLO-World Real-Time Person Detection

A simple Computer Vision project using YOLO-World for real-time human detection through a webcam. This project demonstrates how to deploy an open-vocabulary object detection model with Python and Ultralytics.

## Project Overview

This project uses the YOLO-World model to detect people in real-time from a webcam stream.

The model is configured to identify only the `person` class and display detection results with bounding boxes and confidence scores.

This repository serves as a learning project for:

* Computer Vision
* Object Detection
* YOLO-World
* Python Development
* Git & GitHub Workflow

---

## Features

* Real-time webcam detection
* Open-vocabulary object detection using YOLO-World
* Person detection with confidence score
* Simple and easy-to-understand implementation
* Ready for further development

---

## Technologies Used

* Python
* Ultralytics
* YOLO-World
* OpenCV
* PyTorch

---

## Project Structure

```text
YOLO-World/
│
├── main.py
├── .gitignore
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/natee-s/YOLO-World.git
cd YOLO-World
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment:

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install ultralytics opencv-python
```

---

## Usage

Run the application:

```bash
python main.py
```

The webcam will open automatically and begin detecting people in real-time.

---

## Example Code

```python
from ultralytics import YOLOWorld

model = YOLOWorld("yolov8s-worldv2.pt")

model.set_classes(["person"])

model.predict(
    source=0,
    show=True,
    conf=0.25
)
```

---

## Future Improvements

Planned enhancements include:

* Multi-class object detection
* Person counting system
* PPE Detection (Helmet, Safety Vest)
* Intrusion Detection
* Image and Video File Processing
* Real-time Alert System
* Integration with AI Agents

---

## Learning Outcomes

Through this project I learned:

* How object detection models work
* How to use YOLO-World with custom prompts
* Real-time webcam inference
* Python environment management
* Git and GitHub workflow
* Basic AI deployment concepts

---


