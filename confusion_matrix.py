# confusion_matrix.py
import os
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import load_model
from tensorflow.keras.applications.mobilenet import preprocess_input  # change if using DenseNet/ResNet

from sklearn.metrics import confusion_matrix, classification_report, accuracy_score, precision_score, recall_score, f1_score

# -------------------------
# 1️⃣ Load your trained model
# -------------------------
model_path = ""  # place your trained model here in detection/
model = load_model(model_path)
print("Model loaded successfully!")

# -------------------------
# 2️⃣ Load your test dataset
# -------------------------
# Test images must be in subfolders per class:
# detection/test/normal, detection/test/acne, detection/test/eczema
test_dir = "test"

test_datagen = ImageDataGenerator(preprocessing_function=preprocess_input)

test_generator = test_datagen.flow_from_directory(
    test_dir,
    target_size=(224, 224),  # change if your model uses another input size
    batch_size=32,
    class_mode='categorical',
    shuffle=False  # important for correct confusion matrix
)

print("Test data loaded successfully!")

# -------------------------
# 3️⃣ Make predictions
# -------------------------
y_pred_prob = model.predict(test_generator)
y_pred = np.argmax(y_pred_prob, axis=1)
y_true = test_generator.classes
class_names = list(test_generator.class_indices.keys())

# -------------------------
# 4️⃣ Confusion matrix
# -------------------------
cm = confusion_matrix(y_true, y_pred)
print("Confusion Matrix:\n", cm)

# Plot confusion matrix
plt.figure(figsize=(8,6))
sns.heatmap(cm, annot=True, fmt='d', xticklabels=class_names, yticklabels=class_names, cmap='Blues')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()

# -------------------------
# 5️⃣ Classification report
# -------------------------
report = classification_report(y_true, y_pred, target_names=class_names)
print("Classification Report:\n", report)

# -------------------------
# 6️⃣ Overall metrics
# -------------------------
acc = accuracy_score(y_true, y_pred)
prec = precision_score(y_true, y_pred, average='weighted')
rec = recall_score(y_true, y_pred, average='weighted')
f1 = f1_score(y_true, y_pred, average='weighted')

print(f"Accuracy: {acc*100:.2f}%")
print(f"Precision: {prec*100:.2f}%")
print(f"Recall: {rec*100:.2f}%")
print(f"F1-Score: {f1*100:.2f}%")
