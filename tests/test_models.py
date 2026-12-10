"""Поведінкові тести об'єктної моделі: властивості, dataclass, підтипи, протокол."""

from __future__ import annotations

import dataclasses

import pytest

from kzp_lab07.models import (
    InventorySummary,
    Laptop,
    Peripheral,
    Product,
    highest_support_cost,
)


def _laptop(**overrides: object) -> Laptop:
    fields = {
        "name": "Lenovo IdeaPad 3",
        "category": "Ноутбук",
        "price": 24999.0,
        "warranty": 24,
        "stock": 5,
    }
    fields.update(overrides)
    return Laptop(**fields)


def test_setter_rejects_negative_price() -> None:
    """Властивість price відхиляє від'ємне значення."""
    with pytest.raises(ValueError):
        _laptop(price=-0.01)


def test_setter_accepts_boundary_zero_price() -> None:
    """Нуль - коректне граничне значення ціни (товар може бути безкоштовним зразком)."""
    laptop = _laptop(price=0.0)
    assert laptop.price == 0.0


def test_setter_rejects_negative_stock() -> None:
    """Властивість stock відхиляє від'ємний залишок."""
    with pytest.raises(ValueError):
        _laptop(stock=-1)


def test_setter_accepts_boundary_zero_stock() -> None:
    """Нуль - коректне граничне значення залишку (товар розпродано)."""
    laptop = _laptop(stock=0)
    assert laptop.stock == 0


def test_subtypes_have_different_support_cost() -> None:
    """Перевіряє різні формули оцінювання підтипів на однакових вхідних даних."""
    laptop = Laptop("X", "Ноутбук", 1000.0, 12, 1)
    peripheral = Peripheral("X", "Периферія", 1000.0, 12, 1)
    assert laptop.support_cost() != peripheral.support_cost()


def test_base_product_support_cost_is_not_implemented() -> None:
    """Базовий клас лише оголошує контракт - конкретна формула належить підтипам."""
    product = Product("X", "Інше", 100.0, 1, 1)
    with pytest.raises(NotImplementedError):
        product.support_cost()


def test_equality_compares_same_subtype_and_full_state() -> None:
    """__eq__ порівнює товари одного підтипу за повним станом."""
    assert _laptop() == _laptop()
    assert _laptop(stock=2) != _laptop(stock=5)


def test_equality_with_incompatible_type_is_not_equal() -> None:
    """__eq__ повертає NotImplemented для несумісного типу (порівняння коректне)."""
    assert _laptop() != "Lenovo IdeaPad 3"


def test_str_and_repr_are_distinct() -> None:
    """__str__ для читача, __repr__ - для діагностики."""
    laptop = _laptop()
    assert "грн" in str(laptop)
    assert "Laptop(" in repr(laptop)


def test_summary_dataclass_is_immutable() -> None:
    """Підсумковий dataclass незмінний (frozen=True)."""
    summary = InventorySummary(count=2, stock_value=200.0, average_price=35.0)
    with pytest.raises(dataclasses.FrozenInstanceError):
        summary.count = 3  # type: ignore[misc]


def test_highest_support_cost_uses_duck_typing_not_inheritance() -> None:
    """Якщо об'єкт просто має метод support_cost(), функція працює без успадкування Product."""

    class FakeGadget:
        def support_cost(self) -> float:
            return 999.0

    result = highest_support_cost([_laptop(), FakeGadget()])
    assert isinstance(result, FakeGadget)


def test_highest_support_cost_returns_none_for_empty_input() -> None:
    """Порожній список повертає None, а не виняток."""
    assert highest_support_cost([]) is None


def test_products_can_be_ordered_by_key() -> None:
    """Сортування через key простіше за реалізацію __lt__ для цієї моделі."""
    cheap = _laptop(name="Cheap", price=100.0)
    expensive = _laptop(name="Expensive", price=5000.0)
    ordered = sorted([expensive, cheap], key=lambda product: product.price)
    assert [product.name for product in ordered] == ["Cheap", "Expensive"]
