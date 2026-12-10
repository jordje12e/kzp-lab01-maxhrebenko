"""Перетворення рядків CSV на об'єкти Product (Laptop/Peripheral)."""

from __future__ import annotations

import csv
from pathlib import Path

from kzp_lab07.errors import DataError
from kzp_lab07.models import Laptop, Peripheral, Product

_REQUIRED_COLUMNS = ("name", "category", "price", "warranty", "stock")
_CATEGORY_TO_TYPE: dict[str, type[Product]] = {
    "Ноутбук": Laptop,
    "Периферія": Peripheral,
}


def read_rows(path: Path) -> list[dict[str, str]]:
    """Читає CSV-файл і повертає його рядки як словники рядкових значень."""
    # newline="" передається модулю csv, щоб він сам коректно обробляв роздільники рядків.
    with path.open("r", encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def build_product(row: dict[str, str], row_number: int) -> Product:
    """Перетворює один CSV-рядок на відповідний підтип товару.

    Валідація (формат числа, від'ємні значення, невідома категорія) виконується
    під час створення об'єкта, тому analysis отримує лише коректні товари.
    """
    for column in _REQUIRED_COLUMNS:
        if row.get(column) is None:
            raise DataError(f"Рядок {row_number}: відсутній стовпець '{column}'")

    name = row["name"].strip()
    category = row["category"].strip()
    if not name:
        raise DataError(f"Рядок {row_number}: порожня назва")
    if not category:
        raise DataError(f"Рядок {row_number}: порожня категорія")

    try:
        price = float(row["price"])
        warranty = int(row["warranty"])
        stock = int(row["stock"])
    except (TypeError, ValueError) as error:
        raise DataError(f"Рядок {row_number}: числове поле має помилковий формат") from error

    if warranty < 0:
        raise DataError(f"Рядок {row_number}: гарантія не може бути від'ємною")

    product_type = _CATEGORY_TO_TYPE.get(category)
    if product_type is None:
        raise DataError(f"Рядок {row_number}: невідома категорія '{category}'")

    try:
        return product_type(name, category, price, warranty, stock)
    except ValueError as error:
        # price/stock перевіряються у властивостях Product - тут лише додаємо
        # номер рядка до повідомлення, не ковтаючи виняток мовчки.
        raise DataError(f"Рядок {row_number}: {error}") from error


def load_products(path: Path) -> list[Product]:
    """Читає CSV і повертає список товарів-об'єктів.

    Перша ж помилка (пошкоджений рядок, хибне число, невідома категорія,
    від'ємне значення) зупиняє обробку і передається далі як DataError.
    """
    rows = read_rows(path)
    return [build_product(row, number) for number, row in enumerate(rows, start=1)]
