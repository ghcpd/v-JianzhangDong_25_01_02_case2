class Order:
    """Represents an order."""
    def __init__(self, order_id: int, user_id: int, amount: float) -> None:
        self.id = order_id
        self.user_id = user_id
        self.amount = amount

    def __repr__(self) -> str:
        return (
            f"Order(id={self.id}, user_id={self.user_id}, "
            f"amount={self.amount})"
        )
