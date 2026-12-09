from abc import ABC, abstractmethod


class BaseProduct(ABC):
    """Общие поля и методы для всех товаров."""

    name: str
    description: str
    quantity: int

    @property
    @abstractmethod
    def price(self) -> float:
        """Возвращает цену товара."""
        raise NotImplementedError

    @abstractmethod
    def __str__(self) -> str:
        """Возвращает описание товара для вывода."""
        raise NotImplementedError

    @abstractmethod
    def __add__(self, other: "BaseProduct") -> float:
        """Возвращает общую стоимость запасов двух товаров."""
        raise NotImplementedError
