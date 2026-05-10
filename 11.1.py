# 11.1.py
import os
from PIL import Image, ImageFilter

source_dir = "images"
output_dir = "processed_images"

# Создаем выходную папку
os.makedirs(output_dir, exist_ok=True)

# Проходим по всем файлам в исходной папке
for filename in os.listdir(source_dir):
    file_path = os.path.join(source_dir, filename)
    
    # Проверяем, что это файл
    if os.path.isfile(file_path):
        try:
            img = Image.open(file_path)
            processed = img.filter(ImageFilter.CONTOUR)
            
            # Сохраняем
            name, ext = os.path.splitext(filename)
            output_path = os.path.join(output_dir, f"{name}_processed{ext}")
            processed.save(output_path)
            print(f"Обработан: {filename}")
        except Exception as e:
            print(f"Не удалось обработать {filename}: {e}")
