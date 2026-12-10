"""Обчислення над об'єктами Product: відбір, агрегування та підсумок складу.

Жодна з функцій не перевіряє конкретний підтип (Laptop/Peripheral) - лише
спільні поля та методи базового класу Product.
"""

from __future__ import annotations

from kzp_lab07.models import InventorySummary, Product


def unique_categories(products: list[Product]) -> set[str]:
    """Повертає множину всіх категорій без повторів."""
    return {product.category for product in products}


def names_sorted(products: list[Product]) -> list[str]:
    """Повертає назви всіх товарів у відсортованому порядку."""
    return sorted(product.name for product in products)


def filter_in_stock(products: list[Product]) -> list[Product]:
    """Повертає товари, яких ще є в наявності (залишок більший за нуль)."""
    return [product for product in products if product.stock > 0]


def category_totals(products: list[Product]) -> dict[str, float]:
    """Обчислює вартість залишку (ціна * залишок) за категоріями.

    Ключі словника сортуються, щоб текст звіту не залежав випадково від
    порядку вхідних товарів.
    """
    categories = {product.category for product in products}
    return {
        category: sum(
            product.price * product.stock for product in products if product.category == category
        )
        for category in sorted(categories)
    }


def summarize(
    products: list[Product],
    *metrics: str,
    minimum_amount: float = 0.0,
    **labels: str,
) -> dict[str, object]:
    """Обчислює вибрані метрики для товарів після фільтрування за ціною.

    Повторює контракт лабораторної № 6, але читає значення через атрибути
    об'єктів, а не ключі словника. `*metrics` - назви полів для підсумовування,
    `labels` - перейменування результату. Типове значення `minimum_amount=0.0`
    не є змінюваним об'єктом. Невідома назва поля відхиляється явною помилкою.
    """
    selected = [product for product in products if product.price >= minimum_amount]

    result: dict[str, object] = {"count": len(selected)}
    for metric in metrics:
        if products and any(not hasattr(product, metric) for product in products):
            raise ValueError(f"Невідома метрика: {metric}")
        label = labels.get(metric, metric)
        result[label] = sum(float(getattr(product, metric)) for product in selected)
    return result


def build_summary(products: list[Product]) -> InventorySummary:
    """Формує незмінний підсумок вартості складу (кількість, вартість, середня ціна)."""
    count = len(products)
    stock_value = sum(product.price * product.stock for product in products)
    average_price = (sum(product.price for product in products) / count) if count else 0.0
    return InventorySummary(count=count, stock_value=stock_value, average_price=average_price)
