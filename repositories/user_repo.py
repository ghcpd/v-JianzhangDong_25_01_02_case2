from models.user import User


class UserRepository:
    def __init__(self):
        self.users = []

    def save(self, user: User):
        self.users.append(user)

    def find_by_id(self, id):
        for u in self.users:
            if u.id == id:
                return u
        return None
