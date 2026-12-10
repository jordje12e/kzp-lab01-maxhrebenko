"""Обчислення над типізованими записами: відбір, агрегування та підсумки."""

from __future__ import annotations


def unique_categories(records: list[dict[str, object]]) -> set[str]:
    """Повертає множину всіх категорій без повторів."""
    return {str(record["category"]) for record in records}


def names_sorted(records: list[dict[str, object]]) -> list[str]:
    """Повертає назви всіх записів у відсортованому порядку."""
    return sorted(str(record["name"]) for record in records)


def filter_in_stock(records: list[dict[str, object]]) -> list[dict[str, object]]:
    """Повертає записи, яких ще є в наявності (залишок більший за нуль)."""
    return [record for record in records if record["stock"] > 0]


def category_totals(records: list[dict[str, object]]) -> dict[str, float]:
    """Обчислює суму вартості залишку (ціна * залишок) за категоріями.

    Ключі словника сортуються, щоб текст звіту не залежав випадково від
    порядку вхідних рядків CSV.
    """
    categories = {str(record["category"]) for record in records}
    return {
        category: sum(
            float(record["price"]) * int(record["stock"])
            for record in records
            if record["category"] == category
        )
        for category in sorted(categories)
    }


def summarize(
    records: list[dict[str, object]],
    *metrics: str,
    minimum_amount: float = 0.0,
    **labels: str,
) -> dict[str, object]:
    """Обчислює вибрані метрики для записів після фільтрування за ціною.

    Фільтр (`price >= minimum_amount`) застосовується один раз, після чого всі
    метрики використовують відібрані записи. `*metrics` - кортеж назв полів для
    підсумовування, `labels` - словник перейменувань для результату. Типове
    значення `minimum_amount=0.0` не є змінюваним об'єктом і не створює стану
    між викликами. Невідома назва поля відхиляється явною помилкою, а не
    мовчки ігнорується.
    """
    selected = [record for record in records if float(record["price"]) >= minimum_amount]

    result: dict[str, object] = {"count": len(selected)}
    for metric in metrics:
        if records and any(metric not in record for record in records):
            raise ValueError(f"Невідома метрика: {metric}")
        label = labels.get(metric, metric)
        result[label] = sum(float(record[metric]) for record in selected)
    return result
