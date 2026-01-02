from models.order import Order


class OrderRepository:
    def __init__(self):
        self.orders = []

    def save(self, order: Order):
        self.orders.append(order)

    def find_all(self):
        return self.orders
