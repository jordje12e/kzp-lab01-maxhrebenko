"""Тест сумісності: новий об'єктний звіт має збігатися з попереднім словниковим (лаба № 6).

Еталонний текст обчислено вручну за алгоритмом лабораторної № 6
(category_totals/filter_in_stock/summarize/names_sorted) на тому самому
data/input.csv, який не змінювався між лабораторними роботами № 6 і № 7.
"""

from __future__ import annotations

from pathlib import Path

from kzp_lab07.loader import load_products
from kzp_lab07.reporting import format_report

_EXPECTED_REPORT = (
    "Записів: 7\n"
    "Вартість залишку [Ноутбук]: 240990.00\n"
    "Вартість залишку [Периферія]: 28589.00\n"
    "Товарів у наявності: 5\n"
    "Записів у підсумку: 7\n"
    "Сума цін: 99393.00\n"
    "Сумарний залишок: 21\n"
    "Назви (відсортовано): Asus Vivobook 15, Dell Inspiron 14, HyperX Cloud II, "
    "Kingston SSD 1TB, Lenovo IdeaPad 3, Lenovo IdeaPad 3, Logitech MX Master 3\n"
)


def test_object_based_report_matches_previous_dict_based_report() -> None:
    """Той самий data/input.csv дає побайтово однаковий зовнішній звіт, що й у лабі № 6."""
    data_path = Path(__file__).resolve().parent.parent / "data" / "input.csv"
    products = load_products(data_path)
    assert format_report(products) == _EXPECTED_REPORT
