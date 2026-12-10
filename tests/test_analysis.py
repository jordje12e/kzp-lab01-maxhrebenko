"""Тести обчислень над об'єктами товарів."""

from __future__ import annotations

import pytest

from kzp_lab07.analysis import (
    build_summary,
    category_totals,
    filter_in_stock,
    names_sorted,
    summarize,
    unique_categories,
)
from kzp_lab07.models import Laptop, Peripheral

_PRODUCTS = [
    Laptop("Lenovo IdeaPad 3", "Ноутбук", 1000.0, 24, 5),
    Peripheral("Logitech MX Master 3", "Периферія", 100.0, 12, 7),
    Peripheral("HyperX Cloud II", "Периферія", 50.0, 24, 0),
]


def test_unique_categories() -> None:
    """Повертає множину без повторів."""
    assert unique_categories(_PRODUCTS) == {"Ноутбук", "Периферія"}


def test_names_sorted() -> None:
    """Назви повертаються у відсортованому порядку."""
    assert names_sorted(_PRODUCTS) == [
        "HyperX Cloud II",
        "Lenovo IdeaPad 3",
        "Logitech MX Master 3",
    ]


def test_filter_in_stock_excludes_zero_stock() -> None:
    """Товари з нульовим залишком виключаються."""
    in_stock = filter_in_stock(_PRODUCTS)
    assert [product.name for product in in_stock] == ["Lenovo IdeaPad 3", "Logitech MX Master 3"]


def test_category_totals_sums_price_times_stock() -> None:
    """Вартість залишку за категоріями - сума ціна * залишок."""
    totals = category_totals(_PRODUCTS)
    assert totals == {"Ноутбук": 5000.0, "Периферія": 700.0}


def test_summarize_filters_by_minimum_amount() -> None:
    """Фільтр за мінімальною ціною застосовується один раз для всіх метрик."""
    result = summarize(
        _PRODUCTS, "price", "stock", minimum_amount=100.0, price="ціна", stock="залишок"
    )
    assert result["count"] == 2
    assert result["ціна"] == 1100.0
    assert result["залишок"] == 12.0


def test_summarize_rejects_unknown_metric() -> None:
    """Невідома назва метрики відхиляється явною помилкою."""
    with pytest.raises(ValueError, match="Невідома метрика"):
        summarize(_PRODUCTS, "nonexistent")


def test_build_summary_computes_stock_value_and_average_price() -> None:
    """InventorySummary агрегує вартість складу й середню ціну."""
    summary = build_summary(_PRODUCTS)
    assert summary.count == 3
    assert summary.stock_value == pytest.approx(5000.0 + 700.0 + 0.0)
    assert summary.average_price == pytest.approx((1000.0 + 100.0 + 50.0) / 3)


def test_build_summary_handles_empty_input() -> None:
    """Порожній список не ділить на нуль."""
    summary = build_summary([])
    assert summary.count == 0
    assert summary.stock_value == 0.0
    assert summary.average_price == 0.0
