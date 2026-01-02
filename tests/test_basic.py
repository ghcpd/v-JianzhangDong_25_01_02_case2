from services.user_service import UserService
from services.order_service import OrderService
from config import AppConfig


def test_create_user_and_order():
    user_service = UserService(AppConfig.DB_URL)
    order_service = OrderService(AppConfig.DB_URL)

    user = user_service.create_user("bob", 30)
    assert user.id == 1
    assert user.name == "bob"

    order = order_service.create_order(user.id, 50)
    assert order.id == 1
    assert order.user_id == user.id
    assert order.amount == 50
