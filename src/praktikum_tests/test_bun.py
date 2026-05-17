import pytest
from src.praktikum.bun import Bun

class TestBun:

    @pytest.mark.parametrize(
        "name",
        [
            "Bun",
            "Булочка",
            "Bun123",
            "Bun!",
            "   Bun   "
        ]
    )
    def test_bun_name_create(self, name):
        """Проверка создания названия для булочки"""
        bun = Bun(name, 100.0)

        assert isinstance(bun.get_name(), str)
        assert bun.get_name().strip() != ""
        assert bun.get_name() == name

    @pytest.mark.parametrize(
        "price",
        [
            0.1,
            1.0,
            9999.9,
            100.555,  
        ]
    )
    def test_bun_price_create(self, price):
        """Проверка создания цены для булочки"""
        bun = Bun("test bun", price)
        assert isinstance(bun.get_price(), float)
        assert bun.get_price() > 0
        assert bun.get_price() == price