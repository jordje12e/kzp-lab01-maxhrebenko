"""Читання вхідного CSV і перетворення рядків на типізовані записи."""

from __future__ import annotations

import csv
from pathlib import Path

from kzp_lab06.errors import DataError

_REQUIRED_COLUMNS = ("name", "category", "price", "warranty", "stock")


def read_rows(path: Path) -> list[dict[str, str]]:
    """Читає CSV-файл і повертає його рядки як словники рядкових значень."""
    # newline="" передається модулю csv, щоб він сам коректно обробляв роздільники рядків.
    with path.open("r", encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def parse_record(row: dict[str, str], row_number: int) -> dict[str, object]:
    """Перетворює рядковий запис на типізований: ціна, гарантія і залишок стають числами.

    Помилка значення має містити номер рядка й назву поля, щоб її можна було
    виправити у вхідному файлі.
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

    if price < 0 or warranty < 0 or stock < 0:
        raise DataError(f"Рядок {row_number}: числове поле не може бути від'ємним")

    return {
        "name": name,
        "category": category,
        "price": price,
        "warranty": warranty,
        "stock": stock,
    }


def load_records(path: Path) -> list[dict[str, object]]:
    """Читає CSV і повертає список типізованих записів.

    Перша ж помилка (пошкоджений рядок, хибне число, відсутній стовпець)
    зупиняє обробку і передається далі як DataError - раніше прочитані
    рядки не повертаються частково.
    """
    rows = read_rows(path)
    return [parse_record(row, number) for number, row in enumerate(rows, start=1)]
