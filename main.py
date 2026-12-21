import logging
from datetime import date
from config import BASE_DIR
from generate_sales import generate_daily_sales
from load_sales import collect_sales, load_sales


LOG_DIR = BASE_DIR / 'logs'
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / f'{date.today()}.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)


def main():
    logging.info('Запуск программы')

    if date.today().weekday() == 6:
        logging.info('Воскресенье — продажи не осуществляются')
        return

    try:
        logging.info('Начало генерации продаж')
        generate_daily_sales()
        logging.info('Генерация продаж завершена')

        logging.info('Начало сбора данных')
        sales = collect_sales()
        logging.info(f'Собрано строк: {len(sales)}')

        load_sales(sales)
        logging.info(f'Загружено строк: {len(sales)}')

        logging.info('Обработка завершена успешно')

    except Exception:
        logging.exception('Ошибка при обработке продаж')
        raise


if __name__ == '__main__':
    main()