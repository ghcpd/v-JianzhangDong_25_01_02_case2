from services.user_service import UserService
from services.order_service import OrderService
from config import AppConfig


def main() -> None:
    user_service = UserService(AppConfig.DB_URL)
    order_service = OrderService(AppConfig.DB_URL)

    user = user_service.create_user("alice", 25)
    order_service.create_order(user.id, 100)

    print("Done")


if __name__ == "__main__":
    main()
