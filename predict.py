import os
import cv2
import numpy as np
import tensorflow as tf

# load model
model = tf.keras.models.load_model("plant_disease_model.keras")

# class names (IMPORTANT)
dataset_path = r"C:\Users\SHIVANI CHERALA\Downloads\archive (1)\PlantVillage\PlantVillage"
class_names = sorted(os.listdir(dataset_path))

# input
img_path = input("Enter full image path: ").strip().strip('"')

if not os.path.isfile(img_path):
    print("❌ File not found")
    exit()

print("✔ Image loaded:", img_path)

# preprocess image
img = cv2.imread(img_path)
img = cv2.resize(img, (128, 128))
img = img / 255.0
img = np.expand_dims(img, axis=0)

# prediction
prediction = model.predict(img)

pred_index = np.argmax(prediction)
confidence = np.max(prediction) * 100

print("🌿 Disease:", class_names[pred_index])
print("📊 Confidence:", confidence, "%")