"""
Role-based access control guards.
Provides decorators and functions to check user permissions.
"""

from functools import wraps


def require_admin(func):
    """
    Decorator to require admin role.

    Args:
        func: Function to decorate

    Returns:
        Wrapped function

    Raises:
        PermissionError: If user is not an admin
    """
    @wraps(func)
    def wrapper(user, *args, **kwargs):
        if not user or user.get('role') != 'admin':
            raise PermissionError("Admin access required")
        return func(user, *args, **kwargs)
    return wrapper


def require_authenticated(func):
    """
    Decorator to require authenticated user.

    Args:
        func: Function to decorate

    Returns:
        Wrapped function

    Raises:
        PermissionError: If user is not authenticated
    """
    @wraps(func)
    def wrapper(user, *args, **kwargs):
        if not user:
            raise PermissionError("Authentication required")
        return func(user, *args, **kwargs)
    return wrapper


def check_admin(user):
    """
    Check if user has admin role.

    Args:
        user: User dict or None

    Returns:
        bool: True if admin
    """
    return bool(user and user.get('role') == 'admin')


def check_active(user):
    """
    Check if user account is active.

    Args:
        user: User dict or None

    Returns:
        bool: True if active
    """
    return user and user.get('is_active', False)
