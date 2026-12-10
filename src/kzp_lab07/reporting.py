"""Формування текстового звіту (сумісного з лабораторною № 6) та підсумку супроводу."""

from __future__ import annotations

from pathlib import Path

from kzp_lab07.analysis import (
    build_summary,
    category_totals,
    filter_in_stock,
    names_sorted,
    summarize,
)
from kzp_lab07.models import Product, highest_support_cost


def format_report(products: list[Product]) -> str:
    """Формує текст звіту у стабільному порядку.

    Формат ідентичний лабораторній № 6 (перевірено тестом сумісності
    test_compatibility.py) - зовнішній звіт і CSV-поля не змінюються.
    """
    lines = [f"Записів: {len(products)}"]

    totals = category_totals(products)
    for category, value in sorted(totals.items()):
        lines.append(f"Вартість залишку [{category}]: {value:.2f}")

    in_stock = filter_in_stock(products)
    lines.append(f"Товарів у наявності: {len(in_stock)}")

    summary = summarize(products, "price", "stock", price="Сума цін", stock="Сумарний залишок")
    lines.append(f"Записів у підсумку: {summary['count']}")
    lines.append(f"Сума цін: {summary['Сума цін']:.2f}")
    lines.append(f"Сумарний залишок: {summary['Сумарний залишок']:.0f}")

    lines.append(f"Назви (відсортовано): {', '.join(names_sorted(products))}")
    return "\n".join(lines) + "\n"


def format_support_summary(products: list[Product]) -> str:
    """Формує додатковий блок про об'єктну модель: вартість складу й найдорожчий супровід.

    Цей блок доповнює, а не замінює попередній формат звіту (format_report).
    """
    summary = build_summary(products)
    best = highest_support_cost(products)

    lines = [
        f"Вартість складу: {summary.stock_value:.2f} грн",
        f"Середня ціна: {summary.average_price:.2f} грн",
    ]
    if best is not None:
        lines.append(f"Найдорожчий супровід: {best.name} ({best.support_cost():.2f} грн)")
    else:
        lines.append("Найдорожчий супровід: немає")
    return "\n".join(lines) + "\n"


def write_report(path: Path, text: str) -> None:
    """Записує текст звіту у файл через явний UTF-8.

    `with` гарантує закриття файла, зокрема якщо під час запису виникне виняток.
    """
    with path.open("w", encoding="utf-8", newline="\n") as target:
        target.write(text)
