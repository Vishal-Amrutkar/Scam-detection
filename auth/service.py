"""
Authentication service.
Handles user registration, login, and session management.
"""

from database.repositories.users import get_user_by_email, create_user
from auth.hashing import hash_password, verify_password, validate_password, validate_email


def register_user(name, email, password):
    """
    Register a new user.

    Args:
        name: User's full name
        email: User's email address
        password: Plain text password

    Returns:
        dict: Created user data

    Raises:
        ValueError: If email is invalid, already exists, or password is invalid
    """
    # Validate email format
    is_valid, error_message = validate_email(email)
    if not is_valid:
        raise ValueError(error_message)

    # Check if email exists
    if get_user_by_email(email):
        raise ValueError("Email already exists")

    # Validate password strength
    is_valid, error_message = validate_password(password)
    if not is_valid:
        raise ValueError(error_message)

    # Hash password and create user
    password_hash = hash_password(password)
    return create_user(name, email, password_hash)


def login_user(email, password):
    """
    Authenticate a user.

    Args:
        email: User's email
        password: Plain text password

    Returns:
        dict: User data if authentication successful

    Raises:
        ValueError: If authentication fails
    """
    user = get_user_by_email(email)

    if not user:
        raise ValueError("Invalid credentials")

    if not verify_password(password, user['password_hash']):
        raise ValueError("Invalid credentials")

    return user


def get_user(user_id):
    """
    Get user by ID.

    Args:
        user_id: User ID

    Returns:
        dict: User data or None if not found
    """
    from database.repositories.users import get_user_by_id
    return get_user_by_id(user_id)
