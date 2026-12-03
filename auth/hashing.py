"""
Password hashing utilities using bcrypt.
"""

import re
import bcrypt


def validate_email(email):
    """
    Validate email format.

    Rules:
    - Must contain @
    - Must contain .com

    Args:
        email: Email address string

    Returns:
        tuple: (is_valid, error_message)
    """
    if not email or '@' not in email:
        return False, "Email must contain @"

    if '.com' not in email:
        return False, "Email must end with .com"

    return True, None


def validate_password(password):
    """
    Validate password strength.

    Rules:
    - Minimum 8 characters
    - Must start with an alphabet
    - Must contain at least one numeric value

    Args:
        password: Plain text password

    Returns:
        tuple: (is_valid, error_message)
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"

    if not password[0].isalpha():
        return False, "Password must start with an alphabet"

    if not any(char.isdigit() for char in password):
        return False, "Password must contain at least one numeric value"

    return True, None


def hash_password(password):
    """
    Hash a password using bcrypt.

    Args:
        password: Plain text password

    Returns:
        str: Hashed password
    """
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')


def verify_password(password, password_hash):
    """
    Verify a password against its hash.

    Args:
        password: Plain text password
        password_hash: Hashed password

    Returns:
        bool: True if password matches, False otherwise
    """
    return bcrypt.checkpw(
        password.encode('utf-8'),
        password_hash.encode('utf-8')
    )
