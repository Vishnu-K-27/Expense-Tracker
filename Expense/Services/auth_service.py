"""
Auth Service
────────────
Handles user creation and password changes.
Uses transaction.atomic — if anything fails,
everything is rolled back automatically.
"""
import logging
from django.db           import transaction
from django.contrib.auth import get_user_model

User   = get_user_model()
logger = logging.getLogger("auth.service")


@transaction.atomic
def register_user(data: dict):
    """
    Create a new user account.
    transaction.atomic means:
      - if user saves successfully → committed to DB
      - if anything fails → rolled back, nothing saved
    """
    try:
        user = User.objects.create_user(
            username = data["username"],
            email    = data["email"],
            password = data["password"],
        )
        logger.info("New user registered — email: %s", user.email)
        return user, None

    except Exception as e:
        logger.error("Registration failed: %s", str(e))
        raise


def get_user_by_id(user_id: int):
    try:
        return User.objects.get(id=user_id)
    except User.DoesNotExist:
        logger.warning("User ID %s not found", user_id)
        return None


@transaction.atomic
def change_password(user, old_password: str, new_password: str):
    """
    Change user password.
    transaction.atomic means:
      - if password saves → committed
      - if save fails → rolled back, old password kept
    """
    try:
        if not user.check_password(old_password):
            return False, "Old password is incorrect."

        user.set_password(new_password)
        user.save()
        logger.info("Password changed — user: %s", user.email)
        return True, None

    except Exception as e:
        logger.error("Password change failed: %s", str(e))
        raise