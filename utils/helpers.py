def format_user_name(name: str) -> str:
    """Normalize a user name to lowercase without surrounding whitespace."""
    return name.strip().lower()
