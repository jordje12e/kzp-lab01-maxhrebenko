"""Формування детермінованого текстового звіту та його запис у файл."""

from __future__ import annotations

from pathlib import Path

from kzp_lab06.analysis import category_totals, filter_in_stock, names_sorted, summarize


def format_report(records: list[dict[str, object]]) -> str:
    """Формує текст звіту у стабільному порядку: функції аналізу повертають
    дані, а не готовий текст - форматування виконується окремо.
    """
    lines = [f"Записів: {len(records)}"]

    totals = category_totals(records)
    for category, value in sorted(totals.items()):
        lines.append(f"Вартість залишку [{category}]: {value:.2f}")

    in_stock = filter_in_stock(records)
    lines.append(f"Товарів у наявності: {len(in_stock)}")

    summary = summarize(records, "price", "stock", price="Сума цін", stock="Сумарний залишок")
    lines.append(f"Записів у підсумку: {summary['count']}")
    lines.append(f"Сума цін: {summary['Сума цін']:.2f}")
    lines.append(f"Сумарний залишок: {summary['Сумарний залишок']:.0f}")

    lines.append(f"Назви (відсортовано): {', '.join(names_sorted(records))}")
    return "\n".join(lines) + "\n"


def write_report(path: Path, text: str) -> None:
    """Записує текст звіту у файл через явний UTF-8. `with` гарантує закриття
    файла, зокрема якщо під час запису виникне виняток.
    """
    with path.open("w", encoding="utf-8", newline="\n") as target:
        target.write(text)
