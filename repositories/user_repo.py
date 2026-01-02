from typing import List, Optional
from models.user import User


class UserRepository:
    """In-memory repository for users."""
    def __init__(self) -> None:
        self.users: List[User] = []

    def save(self, user: User) -> None:
        self.users.append(user)

    def find_by_id(self, user_id: int) -> Optional[User]:
        for u in self.users:
            if u.id == user_id:
                return u
        return None
