from services.user_service import UserService
from services.order_service import OrderService
from config import AppConfig
from constants import MAX_ORDER_AMOUNT, DEFAULT_USER_AGE


def test_user_and_order_flow():
    us = UserService(AppConfig.DB_URL)
    osrv = OrderService(AppConfig.DB_URL)
    u = us.create_user("bob", None)
    assert u.age == DEFAULT_USER_AGE
    o = osrv.create_order(u.id, 10)
    assert o.user_id == u.id


def test_order_amount_validation():
    osrv = OrderService(AppConfig.DB_URL)
    try:
        osrv.create_order(1, MAX_ORDER_AMOUNT + 1)
    except ValueError:
        return
    assert False, "Expected ValueError for amount > MAX_ORDER_AMOUNT"
