# 11.3.py
import csv

total = 0
print("Нужно купить:")

with open('products.csv', 'r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        product = row['Продукт']
        quantity = int(row['Количество'])
        price = int(row['Цена'])
        cost = quantity * price
        total += cost
        print(f"{product} - {quantity} шт. за {price} руб.")

print(f"Итоговая сумма: {total} руб.")
