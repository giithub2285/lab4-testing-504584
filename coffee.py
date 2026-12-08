"""
Модуль вузовской кофейни.
Содержит функции для работы с меню, расчёта стоимости заказа и т.д.
Исправленная версия после тестирования.
"""

MENU = {
    "espresso": 150,
    "cappuccino": 250,
    "latte": 220,
    "americano": 180,
    "mocha": 280,
    "tea": 100,
}


def get_price(drink_name):
    """
    Возвращает цену напитка по его названию.

    Args:
        drink_name (str): название напитка

    Returns:
        int: цена напитка

    Raises:
        ValueError: если напитка нет в меню или некорректное имя
    """
    if not isinstance(drink_name, str) or not drink_name.strip():
        raise ValueError("Название напитка должно быть непустой строкой")
    drink_name = drink_name.strip().lower()
    if drink_name not in MENU:
        raise ValueError(f"Напиток '{drink_name}' не найден в меню")
    return MENU[drink_name]


def calculate_order_total(items):
    """
    Рассчитывает общую стоимость заказа.

    Args:
        items (list): список кортежей (название напитка, количество)

    Returns:
        float: общая стоимость

    Raises:
        ValueError: при некорректных данных
    """
    if not isinstance(items, list) or len(items) == 0:
        raise ValueError("Заказ должен быть непустым списком")
    
    total = 0.0
    for item in items:
        if not isinstance(item, (list, tuple)) or len(item) != 2:
            raise ValueError("Каждый элемент должен быть парой (название, количество)")
        name, qty = item
        if not isinstance(qty, (int, float)) or qty <= 0:
            raise ValueError(f"Количество для '{name}' должно быть положительным числом")
        price = get_price(name)
        total += price * qty
    return total


def apply_student_discount(total, is_student=True, discount_rate=0.1):
    """
    Применяет скидку для студентов.

    Args:
        total (float): сумма заказа
        is_student (bool): является ли покупатель студентом
        discount_rate (float): размер скидки (по умолчанию 10%)

    Returns:
        float: сумма со скидкой

    Raises:
        ValueError: при некорректных значениях
    """
    if not isinstance(total, (int, float)) or total < 0:
        raise ValueError("Сумма заказа должна быть неотрицательным числом")
    if not isinstance(discount_rate, (int, float)) or not (0 <= discount_rate <= 1):
        raise ValueError("Размер скидки должен быть числом от 0 до 1")
    if not isinstance(is_student, bool):
        raise ValueError("is_student должен быть булевым значением")
    
    if is_student:
        return total * (1 - discount_rate)
    return total


def validate_order(items, student_id=None):
    """
    Проверяет корректность заказа.

    Args:
        items (list): список позиций
        student_id (str, optional): ID студента для скидки

    Returns:
        bool: True если заказ валиден

    Raises:
        ValueError: при критических ошибках (опционально)
    """
    if student_id is not None:
        if not isinstance(student_id, str) or not student_id.strip():
            return False
        # Простая проверка: ID должен быть числом из 6 цифр (как ИСУ)
        if not (student_id.isdigit() and len(student_id) == 6):
            return False
    
    try:
        calculate_order_total(items)
        return True
    except ValueError:
        return False


def get_menu_items():
    """
    Возвращает список доступных напитков.

    Returns:
        list: названия напитков
    """
    return sorted(list(MENU.keys()))  # сортируем для предсказуемости


def format_receipt(items, total, discount=0):
    """
    Форматирует чек.

    Args:
        items (list): позиции заказа
        total (float): итоговая сумма
        discount (float): применённая скидка

    Returns:
        str: отформатированный чек

    Raises:
        ValueError: при некорректных данных
    """
    if not isinstance(items, list) or len(items) == 0:
        raise ValueError("Список позиций не может быть пустым")
    if not isinstance(total, (int, float)) or total < 0:
        raise ValueError("Итоговая сумма должна быть неотрицательным числом")
    if not isinstance(discount, (int, float)) or discount < 0:
        raise ValueError("Скидка должна быть неотрицательным числом")
    
    lines = ["=== Чек кофейни ==="]
    for name, qty in items:
        price = get_price(name)
        lines.append(f"{name} x{qty} = {price * qty} руб.")
    if discount > 0:
        lines.append(f"Скидка: {discount} руб.")
    lines.append(f"Итого: {total} руб.")
    lines.append("Спасибо за покупку!")
    return "\n".join(lines)

