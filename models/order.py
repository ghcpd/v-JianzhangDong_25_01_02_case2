class Order:
    def __init__(self, id: int, user_id: int, amount: float) -> None:
        self.id = id
        self.user_id = user_id
        self.amount = amount
