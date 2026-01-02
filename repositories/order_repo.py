from models.order import Order


class OrderRepository:
    def __init__(self) -> None:
        self.orders: list[Order] = []

    def save(self, order: Order) -> None:
        self.orders.append(order)

    def find_all(self) -> list[Order]:
        return self.orders
