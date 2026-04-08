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
        return user

    except Exception as e:
        logger.error("Registration failed: %s", str(e))
        raise

def login_user(email: str, password: str):
    """
    Authenticate user with email and password.
    
    Returns:
        (user, None)          → success
        (None, error_message) → failure
    """
    # Step 1 — check if email exists
    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        logger.warning("Login failed — email not found: %s", email)
        return None, "No account found with this email."

    # Step 2 — check if account is active
    if not user.is_active:
        logger.warning("Login failed — account inactive: %s", email)
        return None, "Your account is inactive."

    # Step 3 — check password
    if not user.check_password(password):
        logger.warning("Login failed — wrong password: %s", email)
        return None, "Incorrect password."

    # Step 4 — success
    logger.info("Login successful — email: %s", email)
    return user, None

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