"""Об'єктна модель товарів магазину техніки (варіант 10, лабораторна робота № 7).

Базовий клас Product зберігає спільний стан і контракт support_cost. Підтипи
Laptop і Peripheral по-різному оцінюють вартість супроводу, а протокол Supported
дає змогу аналізувати товари обох підтипів без перевірки конкретного класу.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class Supported(Protocol):
    """Описує протокол об'єктів, які вміють оцінювати вартість супроводу."""

    def support_cost(self) -> float:
        """Повертає оцінку вартості супроводу об'єкта."""
        ...


class Product:
    """Базовий товар магазину техніки зі спільним станом і контрактом support_cost."""

    def __init__(self, name: str, category: str, price: float, warranty: int, stock: int) -> None:
        """Створює товар і перевіряє ціну та залишок через властивості."""
        self.name = name
        self.category = category
        self.price = price
        self.warranty = warranty
        self.stock = stock

    @property
    def price(self) -> float:
        """Повертає ціну товару."""
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        """Встановлює невід'ємну ціну товару.

        Внутрішнє поле _price не викликає setter повторно й не створює рекурсію.
        """
        if value < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self._price = value

    @property
    def stock(self) -> int:
        """Повертає залишок товару на складі."""
        return self._stock

    @stock.setter
    def stock(self, value: int) -> None:
        """Встановлює невід'ємний залишок товару (нуль - коректне граничне значення)."""
        if value < 0:
            raise ValueError("Залишок не може бути від'ємним")
        self._stock = value

    def support_cost(self) -> float:
        """Оголошує операцію оцінювання вартості супроводу для підтипів."""
        raise NotImplementedError

    def __str__(self) -> str:
        """Повертає коротке подання товару для читача."""
        return f"{self.name}: {self.price:.2f} грн (залишок {self.stock})"

    def __repr__(self) -> str:
        """Повертає діагностичне подання товару."""
        return (
            f"{type(self).__name__}(name={self.name!r}, category={self.category!r}, "
            f"price={self.price!r}, warranty={self.warranty!r}, stock={self.stock!r})"
        )

    def __eq__(self, other: object) -> bool:
        """Порівнює товари одного конкретного підтипу за повним станом.

        __eq__ має повертати NotImplemented для несумісного типу, щоб Python
        міг спробувати симетричний варіант порівняння.
        """
        if not isinstance(other, Product):
            return NotImplemented
        return type(self) is type(other) and self.__dict__ == other.__dict__

    def __hash__(self) -> int:
        """Товари зберігаються у списках, а не множинах/словникових ключах."""
        return id(self)


class Laptop(Product):
    """Описує ноутбук із підвищеною вартістю апаратного й програмного супроводу."""

    def support_cost(self) -> float:
        """Обчислює вартість супроводу ноутбука за ціною та гарантією.

        Спільний метод має однакову назву, але формула належить підтипу.
        """
        return self.price * 0.03 + self.warranty * 5.0


class Peripheral(Product):
    """Описує периферійний пристрій із дешевшим супроводом."""

    def support_cost(self) -> float:
        """Обчислює вартість супроводу периферії за ціною та гарантією."""
        return self.price * 0.01 + self.warranty * 1.5


@dataclass(frozen=True)
class InventorySummary:
    """Зберігає незмінний підсумок вартості складу (кількість, вартість, середня ціна)."""

    count: int
    stock_value: float
    average_price: float


def highest_support_cost(products: list[Supported]) -> Supported | None:
    """Повертає товар із найбільшою вартістю супроводу або None для порожнього входу.

    Функція знає лише про support_cost, тому новий підтип не потребує змін тут
    (качина типізація - жодних isinstance-перевірок конкретного класу).
    """
    return max(products, key=lambda product: product.support_cost(), default=None)
