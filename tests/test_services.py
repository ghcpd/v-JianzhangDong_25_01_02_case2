import pytest
from services.user_service import UserService
from services.order_service import OrderService
from constants import DEFAULT_USER_AGE, MAX_ORDER_AMOUNT


def test_create_user_default_age():
    svc = UserService("sqlite:///:memory:")
    user = svc.create_user("bob")
    assert user.age == DEFAULT_USER_AGE


def test_create_order_amount_limit():
    svc = OrderService("sqlite:///:memory:")
    with pytest.raises(ValueError):
        svc.create_order(1, MAX_ORDER_AMOUNT + 1)
