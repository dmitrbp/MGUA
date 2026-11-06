import pytest


# def discount(price, is_vip):
#     if is_vip:
#         return price * 0.8
#     return price


def discount(price: float, is_vip: bool) -> float:
    if price < 0:
        raise ValueError("Цена не может быть отрицательной")
    return price * 0.8 if is_vip else price


def test_vip_discount():
    assert discount(100, is_vip=True) == 80.0


def test_regular_no_discount():
    assert discount(100, is_vip=False) == 100.0


def test_negative_price_raises():
    with pytest.raises(ValueError):
        discount(-10, is_vip=True)
