import pytest

from src.base_product import BaseProduct
from src.creation_log_mixin import CreationLogMixin
from src.lawn_grass import LawnGrass
from src.product import Product
from src.smartphone import Smartphone


def test_base_product_is_abstract():
    with pytest.raises(TypeError):
        BaseProduct()


def test_product_inheritance():
    assert issubclass(Product, BaseProduct)
    assert issubclass(Product, CreationLogMixin)
    assert Smartphone.__bases__ == (Product,)
    assert LawnGrass.__bases__ == (Product,)


@pytest.mark.parametrize(
    "product_class,args,expected",
    [
        (Product, ("Чай", "Чёрный", 100, 10), "Product('Чай', 'Чёрный', 100, 10)"),
        (
            Smartphone,
            ("Смартфон", "Для связи", 10000, 2, 95.5, "Модель 1", 128, "Синий"),
            "Smartphone('Смартфон', 'Для связи', 10000, 2, 95.5, 'Модель 1', 128, 'Синий')",
        ),
        (
            LawnGrass,
            ("Трава", "Для сада", 500, 3, "Россия", "7 дней", "Зелёный"),
            "LawnGrass('Трава', 'Для сада', 500, 3, 'Россия', '7 дней', 'Зелёный')",
        ),
    ],
)
def test_product_creation_log(product_class, args, expected, capsys):
    product = product_class(*args)

    assert repr(product) == expected
    assert capsys.readouterr().out == f"{expected}\n"
