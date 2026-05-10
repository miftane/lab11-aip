# 11.2.py
import os
from PIL import Image

source_dir = "images"
allowed_extensions = ('.jpg', '.jpeg', '.png')

for filename in os.listdir(source_dir):
    if filename.lower().endswith(allowed_extensions):
        file_path = os.path.join(source_dir, filename)
        try:
            img = Image.open(file_path)
            print(f"Файл: {filename}")
            print(f"  Размер: {img.size}")
            print(f"  Формат: {img.format}")
            print(f"  Цветовая модель: {img.mode}")
            print("-" * 30)
        except Exception as e:
            print(f"Ошибка при открытии {filename}: {e}")
