from typing import List
from models.order import Order


class OrderRepository:
    """In-memory repository for orders."""
    def __init__(self) -> None:
        self.orders: List[Order] = []

    def save(self, order: Order) -> None:
        self.orders.append(order)

    def find_all(self) -> List[Order]:
        return self.orders
