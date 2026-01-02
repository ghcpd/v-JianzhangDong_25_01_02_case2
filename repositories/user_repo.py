from typing import Optional
from models.user import User


class UserRepository:
    """Repository for User objects (in-memory)."""

    def __init__(self):
        self.users = []

    def save(self, user: User) -> None:
        self.users.append(user)

    def find_by_id(self, user_id: int) -> Optional[User]:
        for u in self.users:
            if u.id == user_id:
                return u
        return None
