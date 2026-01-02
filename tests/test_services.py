from services.user_service import UserService
from services.order_service import OrderService
from utils.helpers import format_user_name
from config import AppConfig


def test_create_user_default_age() -> None:
    svc = UserService(AppConfig.DB_URL)
    user = svc.create_user("bob")
    assert user.age == 18
    assert user.name == "bob"


def test_create_order_raises_on_large_amount() -> None:
    svc = OrderService(AppConfig.DB_URL)
    try:
        svc.create_order(1, 10_000)
        raised = False
    except ValueError:
        raised = True
    assert raised


def test_format_user_name() -> None:
    assert format_user_name(" Alice ") == "alice"


def test_app_main_runs_without_error(capsys) -> None:
    import app

    app.main()
    captured = capsys.readouterr()
    assert "Done" in captured.out
