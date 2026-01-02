from typing import List
from models.order import Order


class OrderRepository:
    """Repository for Order objects (in-memory)."""

    def __init__(self):
        self.orders = []

    def save(self, order: Order) -> None:
        self.orders.append(order)

    def find_all(self) -> List[Order]:
        return self.orders
