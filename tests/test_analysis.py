import pytest

from kzp_lab06.analysis import (
    category_totals,
    filter_in_stock,
    names_sorted,
    summarize,
    unique_categories,
)

_RECORDS = [
    {"name": "B", "category": "A", "price": 10.0, "warranty": 12, "stock": 1},
    {"name": "A", "category": "A", "price": 2.5, "warranty": 6, "stock": 0},
    {"name": "C", "category": "B", "price": 4.0, "warranty": 6, "stock": 2},
]


def test_unique_categories_has_no_duplicates() -> None:
    assert unique_categories(_RECORDS) == {"A", "B"}


def test_names_sorted_returns_alphabetical_order() -> None:
    assert names_sorted(_RECORDS) == ["A", "B", "C"]


def test_filter_in_stock_keeps_only_positive_stock() -> None:
    assert [record["name"] for record in filter_in_stock(_RECORDS)] == ["B", "C"]


def test_category_totals_sums_stock_value_per_category() -> None:
    assert category_totals(_RECORDS) == {"A": 10.0, "B": 8.0}


def test_category_totals_on_empty_list_is_empty_dict() -> None:
    assert category_totals([]) == {}


def test_summarize_applies_minimum_amount_filter_and_labels() -> None:
    summary = summarize(
        _RECORDS, "price", "stock", minimum_amount=4.0, price="Сума цін", stock="Залишок"
    )

    assert summary["count"] == 2
    assert summary["Сума цін"] == 14.0
    assert summary["Залишок"] == 3


def test_summarize_unknown_metric_raises_value_error() -> None:
    with pytest.raises(ValueError, match="Невідома метрика"):
        summarize(_RECORDS, "unknown_field")


def test_summarize_on_empty_list_returns_zero_for_each_metric() -> None:
    summary = summarize([], "price", price="Сума цін")

    assert summary == {"count": 0, "Сума цін": 0.0}
