from repositories.order_repo import OrderRepository
from models.order import Order
from constants import MAX_ORDER_AMOUNT


class OrderService:
    def __init__(self, db_url):
        self.repo = OrderRepository()
        self.db_url = db_url

    def create_order(self, user_id, amount):
        if amount > MAX_ORDER_AMOUNT:
            raise ValueError("amount too large")
        order = Order(len(self.repo.orders) + 1, user_id, amount)
        self.repo.save(order)
        return order
