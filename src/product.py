from typing import Any

from src.base_product import BaseProduct
from src.creation_log_mixin import CreationLogMixin


class Product(BaseProduct, CreationLogMixin):
    """Товар магазина."""

    _repr_fields: tuple[str, ...] = ("name", "description", "price", "quantity")

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        if quantity == 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity
        super().__init__()

    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: BaseProduct) -> float:
        """Общая стоимость двух товаров на складе."""
        if type(self) is not type(other):
            raise TypeError("Можно складывать только товары одного класса")
        return self.price * self.quantity + other.price * other.quantity

    @classmethod
    def new_product(cls, product_data: dict[str, Any], products: list["Product"] | None = None) -> "Product":
        """Создает товар из словаря.

        Если передан список товаров и в нем уже есть товар с таким же названием,
        то новый товар не создается: количество складывается, а цена берется большая.
        """
        if products:
            for product in products:
                if product.name.lower() == product_data["name"].lower():
                    product.quantity += product_data["quantity"]
                    product.price = max(product.price, product_data["price"])
                    return product

        return cls(
            product_data["name"],
            product_data["description"],
            product_data["price"],
            product_data["quantity"],
        )

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return

        if new_price < self.__price:
            try:
                answer = input(f"Цена снижается с {self.__price} до {new_price}. Подтвердить? (y/n): ")
            except EOFError:
                answer = ""
            if answer.strip().lower() != "y":
                print("Изменение цены отменено")
                return

        self.__price = new_price
