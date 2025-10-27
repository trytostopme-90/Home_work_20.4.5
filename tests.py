import json
from collections import defaultdict

# Указываем имя файла с данными заказов
ORDERS_FILE_PATH = "test_orders_data.json"


def load_orders(filename: str):
    """
    Считывает данные заказов из указанного JSON-файла.
    """
    try:
        with open(filename, "r", encoding="utf-8") as file:
            # json.load() преобразует содержимое файла в словарь Python
            return json.load(file)
    except FileNotFoundError:
        print(f"Ошибка: Файл '{filename}' не найден.")
        return None
    except json.JSONDecodeError:
        print(f"Ошибка: Не удалось декодировать JSON из файла '{filename}'. Проверьте его формат.")
        return None


def analyze_orders(orders: dict):
    """
    Обрабатывает словарь заказов и выводит требуемую статистику.
    """
    if not orders:
        print("Нет данных для анализа.")
        return

    # Инициализация переменных для агрегации данных
    max_price = 0
    max_order_price_num = ''
    max_quantity = 0
    max_order_quantity_num = ''
    total_orders_price = 0
    total_orders_count = len(orders)

    orders_per_day = defaultdict(int)
    orders_per_user = defaultdict(int)
    total_price_per_user = defaultdict(float)

    # --- Единый цикл обработки данных ---
    for order_num, orders_data in orders.items():
        # Извлечение данных
        date = orders_data['date']
        user_id = orders_data['user_id']
        quantity = orders_data['quantity']
        price = orders_data['price']

        # 1. Самый дорогой заказ
        if price > max_price:
            max_order_price_num = order_num
            max_price = price

        # 2. Заказ с самым большим количеством товаров
        if quantity > max_quantity:
            max_order_quantity_num = order_num
            max_quantity = quantity

        # Агрегация для подсчетов по дням/пользователям и среднего
        orders_per_day[date] += 1
        orders_per_user[user_id] += 1
        total_price_per_user[user_id] += price
        total_orders_price += price

    # --- Финальные расчеты ---
    max_orders_day = max(orders_per_day, key=orders_per_day.get)
    max_orders_user = max(orders_per_user, key=orders_per_user.get)
    max_total_price_user = max(total_price_per_user, key=total_price_per_user.get)

    avg_order_price = total_orders_price / total_orders_count if total_orders_count else 0

    # --- Вывод результатов ---
    print("--- Результаты анализа заказов ---")
    print(f"1. Самый дорогой заказ: №{max_order_price_num}, стоимость: {max_price}")
    print(f"2. Заказ с самым большим количеством товаров: №{max_order_quantity_num}, количество: {max_quantity}")
    print(f"3. День с наибольшим количеством заказов: {max_orders_day} ({orders_per_day[max_orders_day]} заказов)")
    print(
        f"4. Пользователь с наибольшим количеством заказов: ID {max_orders_user} ({orders_per_user[max_orders_user]} заказов)")
    print(
        f"5. Пользователь с самой большой суммарной стоимостью заказов: ID {max_total_price_user}, сумма: {total_price_per_user[max_total_price_user]:.2f}")
    print(f"6. Средняя стоимость заказа: {avg_order_price:.2f}")
    print(f"7. Средняя стоимость товаров (как средняя стоимость заказа): {avg_order_price:.2f}")


# --- Запуск программы ---
if __name__ == "__main__":
    orders_data = load_orders(ORDERS_FILE_PATH)
    if orders_data:
        analyze_orders(orders_data)