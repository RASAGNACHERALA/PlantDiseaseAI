import os

dataset_path = r"C:\Users\SHIVANI CHERALA\Downloads\archive (1)\PlantVillage\PlantVillage"

classes = os.listdir(dataset_path)

print("Total classes:", len(classes))
print("First 5 classes:", classes[:5])