from datetime import date
from pathlib import Path
import random
import csv
from config import (
    SHOP_COUNT,
    CASH_COUNT,
    MIN_RECEIPTS,
    MAX_RECEIPTS,
    MIN_ITEMS,
    MAX_ITEMS,
    PRODUCTS,
    DATA_DIR
)

#Создаём функцию генерации товарной позиции
def generate_row(doc_id):
    product = random.choice(PRODUCTS)
    amount = random.randint(1, 3)
    discount = 0
    row = {'doc_id':doc_id, 'item':product['item'], 'category':product['category'], 'amount': amount, 'price':product['price'], 'discount': discount}
    return row

#Генерация целого чека
def generate_receipt(doc_id):
    receipt = []
    items_count = random.randint(MIN_ITEMS, MAX_ITEMS)
    for _ in range(items_count):
        receipt.append(generate_row(doc_id))
    return receipt

#Генерируем продажи одной кассы за день
def generate_cash_sales():
    sales = []
    receipts_count = random.randint(MIN_RECEIPTS, MAX_RECEIPTS)
    for doc_id in range(1, receipts_count + 1):
        sales.extend(generate_receipt(doc_id))
    return sales

#Запись продаж в CSV-файл
def save_sales_to_csv(sales, file_path):
    fieldnames = ['doc_id', 'item', 'category', 'amount', 'price', 'discount']
    with open(file_path, mode='w', encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames)
        writer.writeheader()
        writer.writerows(sales)

# Генерация продаж всей торговой сети
def generate_daily_sales():
    today = date.today()
    if today.weekday() == 6:
        return
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for shop in range(1, SHOP_COUNT+1):
        for cash in range(1, CASH_COUNT+1):
            sales = generate_cash_sales()
            filename = f'{shop}_{cash}.csv'
            file_path = DATA_DIR / filename
            save_sales_to_csv(sales, file_path)

if __name__ == '__main__':
    generate_daily_sales()
