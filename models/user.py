class User:
    """Represents a user."""
    def __init__(self, user_id: int, name: str, age: int) -> None:
        self.id = user_id
        self.name = name
        self.age = age

    def __repr__(self) -> str:
        return f"User(id={self.id}, name={self.name!r}, age={self.age})"
