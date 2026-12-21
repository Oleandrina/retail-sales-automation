from config import DATA_DIR
import csv
from datetime import datetime
import os
import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import execute_values
from decimal import Decimal

load_dotenv()

#Создаю функцию поиска кассовых файлов
def find_sales_files():
    sales_files= []   
    for file in DATA_DIR.glob('*.csv'):
        parts = file.stem.split('_')
        if len(parts) == 2 and parts[0].isdecimal() and parts[1].isdecimal():
            shop_id = int(parts[0])
            cash_id = int(parts[1])
            sales_files.append(
                {'file_path': file, 'shop_id': shop_id , 'cash_id': cash_id}
                )
    return sales_files


#Создаём функцию чтения файла
def read_sales_file(file_info):
    rows = []
    file_path = file_info['file_path']
    shop_id = file_info['shop_id']
    cash_id = file_info['cash_id']

    sale_date = datetime.fromtimestamp(
        file_path.stat().st_mtime
    ).date()

    with open(file_path, encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file)

        for row in reader:
            row['sale_date'] = sale_date
            row['shop_id'] = shop_id
            row['cash_id'] = cash_id

            row['doc_id'] = int(row['doc_id'])
            row['amount'] = int(row['amount'])

            row['price'] = Decimal(row['price'])
            row['discount'] = Decimal(row['discount'])

            rows.append(row)

    return rows

#Читаем сразу все кассовые файлы
def collect_sales():
    all_sales = []

    for file_info in find_sales_files():
        rows = read_sales_file(file_info)
        all_sales.extend(rows)

    return all_sales

def get_connection():
    return psycopg2.connect(
        host=os.getenv('DB_HOST'),
        port=os.getenv('DB_PORT'),
        dbname=os.getenv('DB_NAME'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD')
    )

def load_sales(sales):
    if not sales:
        print('Нет данных для загрузки')
        return

    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            batches = {
                (row['sale_date'], row['shop_id'], row['cash_id'])
                for row in sales
            }

            cursor.executemany(
                '''
                DELETE FROM sales
                WHERE sale_date = %s
                  AND shop_id = %s
                  AND cash_id = %s
                ''',
                list(batches)
            )

            query = '''
                INSERT INTO sales (
                    sale_date, shop_id, cash_id,
                    doc_id, item, category,
                    amount, price, discount
                )
                VALUES %s
            '''

            values = [
                (
                    row['sale_date'],
                    row['shop_id'],
                    row['cash_id'],
                    row['doc_id'],
                    row['item'],
                    row['category'],
                    row['amount'],
                    row['price'],
                    row['discount']
                )
                for row in sales
            ]

            execute_values(cursor, query, values)

        conn.commit()
        print(f'Загружено строк: {len(sales)}')

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()

if __name__ == '__main__':
    sales = collect_sales()
    load_sales(sales)