"""Тести перетворення CSV-рядків на об'єкти товарів."""

from __future__ import annotations

import pytest

from kzp_lab07.errors import DataError
from kzp_lab07.loader import build_product, load_products
from kzp_lab07.models import Laptop, Peripheral

_VALID_ROW = {
    "name": "Lenovo IdeaPad 3",
    "category": "Ноутбук",
    "price": "24999.0",
    "warranty": "24",
    "stock": "5",
}


def test_build_product_creates_laptop_for_known_category() -> None:
    """Категорія 'Ноутбук' відображається у підтип Laptop."""
    product = build_product(_VALID_ROW, 1)
    assert isinstance(product, Laptop)
    assert product.name == "Lenovo IdeaPad 3"


def test_build_product_creates_peripheral_for_known_category() -> None:
    """Категорія 'Периферія' відображається у підтип Peripheral."""
    row = {**_VALID_ROW, "category": "Периферія"}
    product = build_product(row, 1)
    assert isinstance(product, Peripheral)


def test_build_product_rejects_unknown_category() -> None:
    """Невідома категорія - DataError з номером рядка."""
    row = {**_VALID_ROW, "category": "Планшети"}
    with pytest.raises(DataError, match="Рядок 1"):
        build_product(row, 1)


def test_build_product_rejects_missing_column() -> None:
    """Відсутній обов'язковий стовпець - DataError."""
    row = {key: value for key, value in _VALID_ROW.items() if key != "stock"}
    with pytest.raises(DataError, match="stock"):
        build_product(row, 2)


def test_build_product_rejects_empty_name() -> None:
    """Порожня назва - DataError."""
    row = {**_VALID_ROW, "name": "   "}
    with pytest.raises(DataError, match="назва"):
        build_product(row, 3)


def test_build_product_rejects_bad_number() -> None:
    """Хибний формат числового поля - DataError."""
    row = {**_VALID_ROW, "price": "дорого"}
    with pytest.raises(DataError, match="формат"):
        build_product(row, 4)


def test_build_product_rejects_negative_warranty() -> None:
    """Від'ємна гарантія - DataError."""
    row = {**_VALID_ROW, "warranty": "-1"}
    with pytest.raises(DataError, match="гарантія"):
        build_product(row, 5)


def test_build_product_rejects_negative_price_via_property() -> None:
    """Від'ємна ціна відхиляється властивістю Product.price, обгорнутою в DataError."""
    row = {**_VALID_ROW, "price": "-10"}
    with pytest.raises(DataError, match="Рядок 6"):
        build_product(row, 6)


def test_load_products_stops_on_first_error(tmp_path) -> None:
    """Перший пошкоджений рядок зупиняє обробку - часткові результати не повертаються."""
    csv_path = tmp_path / "input.csv"
    csv_path.write_text(
        "name,category,price,warranty,stock\n"
        "Good,Ноутбук,100.0,12,1\n"
        "Bad,Ноутбук,not-a-number,12,1\n",
        encoding="utf-8",
    )
    with pytest.raises(DataError):
        load_products(csv_path)


def test_load_products_reads_all_valid_rows(tmp_path) -> None:
    """Коректний файл повертає товар на кожен рядок даних."""
    csv_path = tmp_path / "input.csv"
    csv_path.write_text(
        "name,category,price,warranty,stock\n"
        "Lenovo IdeaPad 3,Ноутбук,24999.0,24,5\n"
        "Logitech MX Master 3,Периферія,2999.0,12,7\n",
        encoding="utf-8",
    )
    products = load_products(csv_path)
    assert len(products) == 2
    assert isinstance(products[0], Laptop)
    assert isinstance(products[1], Peripheral)


def test_load_products_handles_empty_input(tmp_path) -> None:
    """Файл лише з заголовком повертає порожній список, а не помилку."""
    csv_path = tmp_path / "input.csv"
    csv_path.write_text("name,category,price,warranty,stock\n", encoding="utf-8")
    assert load_products(csv_path) == []
