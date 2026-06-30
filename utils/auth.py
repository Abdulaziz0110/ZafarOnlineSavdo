from config import ADMIN_ID


def is_admin(user_id: int) -> bool:
    return str(user_id) == str(ADMIN_ID)
