import os
import numpy as np
import cv2
from sklearn.model_selection import train_test_split
from tensorflow.keras.utils import to_categorical
import tensorflow as tf

# dataset path
dataset_path = r"C:\Users\SHIVANI CHERALA\Downloads\archive (1)\PlantVillage\PlantVillage"

IMG_SIZE = 128
data = []
labels = []

# get class names
classes =sorted( os.listdir(dataset_path))
print("Loading dataset...")

for i, cls in enumerate(classes):
    class_path = os.path.join(dataset_path, cls)

    for img_name in os.listdir(class_path):
        try:
            img_path = os.path.join(class_path, img_name)
            img = cv2.imread(img_path)
            img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
            data.append(img)
            labels.append(i)
        except:
            pass

print("Dataset loaded!")

# convert to numpy
data = np.array(data) / 255.0
labels = np.array(labels)

# train-test split
X_train, X_test, y_train, y_test = train_test_split(
    data, labels, test_size=0.2, random_state=42
)

# one-hot encoding
y_train = to_categorical(y_train, len(classes))
y_test = to_categorical(y_test, len(classes))

# CNN model
model = tf.keras.Sequential([
    tf.keras.layers.Conv2D(32, (3,3), activation='relu', input_shape=(128,128,3)),
    tf.keras.layers.MaxPooling2D(2,2),

    tf.keras.layers.Conv2D(64, (3,3), activation='relu'),
    tf.keras.layers.MaxPooling2D(2,2),

    tf.keras.layers.Conv2D(128, (3,3), activation='relu'),
    tf.keras.layers.MaxPooling2D(2,2),

    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(128, activation='relu'),
    tf.keras.layers.Dense(len(classes), activation='softmax')
])

model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

print("Training model...")

model.fit(X_train, y_train, epochs=5, validation_data=(X_test, y_test))

model.save("plant_disease_model.keras")
print("Model saved successfully!")
