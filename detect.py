from ultralytics import YOLO

# load model
model = YOLO("models/detects_best.pt")

# run prediction
results = model("test.jpg", conf=0.25)

# show result (YOLOv8 fix)
results[0].show()
