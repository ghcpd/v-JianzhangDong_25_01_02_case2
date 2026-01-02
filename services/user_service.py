from repositories.user_repo import UserRepository
from models.user import User
from constants import DEFAULT_USER_AGE


class UserService:
    """Service layer for user operations."""

    def __init__(self, db_url: str) -> None:
        self.repo = UserRepository()
        self.db_url = db_url

    def create_user(self, name: str, age: int | None = None) -> User:
        if age is None:
            age = DEFAULT_USER_AGE
        user = User(len(self.repo.users) + 1, name, age)
        self.repo.save(user)
        return user
