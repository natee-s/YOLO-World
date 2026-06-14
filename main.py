from ultralytics import YOLOWorld

model = YOLOWorld("yolov8s-worldv2.pt")

model.set_classes(["person","phone"])

model.predict(
    source=0,
    show=True,
    conf=0.25
)
