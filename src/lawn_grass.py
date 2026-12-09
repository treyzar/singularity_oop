from src.product import Product


class LawnGrass(Product):
    """Газонная трава с условиями прорастания."""

    _repr_fields = Product._repr_fields + ("country", "germination_period", "color")

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: str,
        color: str,
    ) -> None:
        self.country = country
        self.germination_period = germination_period
        self.color = color
        super().__init__(name, description, price, quantity)
