from src.product import Product


class Smartphone(Product):
    """Смартфон с характеристиками модели."""

    _repr_fields = Product._repr_fields + ("efficiency", "model", "memory", "color")

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color
        super().__init__(name, description, price, quantity)
