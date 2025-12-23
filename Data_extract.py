import kagglehub
import shutil
import os

# Download latest version
path = kagglehub.dataset_download("andrewmvd/car-plate-detection")

print("Path to dataset files:", path)

# Copier vers un dossier spécifique
destination = "./car_plate_dataset"
shutil.copytree(path, destination, dirs_exist_ok=True)
print(f"Copié vers: {destination}")

