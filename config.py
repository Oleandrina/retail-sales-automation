from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / 'data'
SHOP_COUNT = 3
CASH_COUNT = 2
MIN_RECEIPTS = 10
MAX_RECEIPTS = 30
MIN_ITEMS = 1
MAX_ITEMS = 5
PRODUCTS = [
    {"item": "Молоко", "category": "Молочные продукты", "price": 95},
    {"item": "Кефир", "category": "Молочные продукты", "price": 85},
    {"item": "Сливки", "category": "Молочные продукты", "price": 95},
    {"item": "Макароны", "category": "Бакалея", "price": 35},
    {"item": "Пшено", "category": "Бакалея", "price": 25},
    {"item": "Батон", "category": "Бакалея", "price": 45},
    {"item": "Тархун", "category": "Напитки", "price": 55},
    {"item": "Вода", "category": "Напитки", "price": 15},
    {"item": "Сок", "category": "Напитки", "price": 44},
    {"item": "Сало", "category": "Мясная гастрономия", "price": 145},
    {"item": "Колбаса", "category": "Мясная гастрономия", "price": 200},
    {"item": "Балык", "category": "Мясная гастрономия", "price": 160},
    {"item": "Огурцы", "category": "Овощи", "price": 135},
    {"item": "Помидоры", "category": "Овощи", "price": 125},
    {"item": "Редис", "category": "Овощи", "price": 95}
]
