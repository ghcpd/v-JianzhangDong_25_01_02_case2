def format_user_name(name: str) -> str:
    """Normalize a user name for storage/comparison."""
    return name.strip().lower()
