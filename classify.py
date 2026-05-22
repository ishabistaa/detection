from ultralytics import YOLO

# load classification model
model = YOLO("models/classify_best.pt")

# run classification
results = model("test11.jpg")

# get top prediction
probs = results[0].probs
top_class = probs.top1
confidence = probs.top1conf

# get class name
class_name = model.names[top_class]

print("Predicted Skin Type:", class_name)
print("Confidence:", float(confidence))
