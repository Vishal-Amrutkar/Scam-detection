"""
User repository for database operations related to user management.
"""

from database.connection import execute_query


def get_user_by_email(email):
    """
    Get user by email.

    Args:
        email: User's email

    Returns:
        dict with user data or None if not found
    """
    query = """
        SELECT user_id, name, email, password_hash, role, created_at
        FROM users
        WHERE email = %s
    """
    result = execute_query(query, (email,), fetch=True)
    if result:
        row = result[0]
        return {
            'user_id': row[0],
            'name': row[1],
            'email': row[2],
            'password_hash': row[3],
            'role': row[4],
            'created_at': row[5]
        }
    return None


def get_user_by_id(user_id):
    """
    Get user by ID.

    Args:
        user_id: User ID

    Returns:
        dict with user data or None if not found
    """
    query = """
        SELECT user_id, name, email, password_hash, role, created_at
        FROM users
        WHERE user_id = %s
    """
    result = execute_query(query, (user_id,), fetch=True)
    if result:
        row = result[0]
        return {
            'user_id': row[0],
            'name': row[1],
            'email': row[2],
            'password_hash': row[3],
            'role': row[4],
            'created_at': row[5]
        }
    return None


def create_user(name, email, password_hash, role='user'):
    """
    Create a new user.

    Args:
        name: User's full name
        email: User's email
        password_hash: Hashed password
        role: User role (default: 'user')

    Returns:
        dict with created user data
    """
    query = """
        INSERT INTO users (name, email, password_hash, role)
        VALUES (%s, %s, %s, %s)
    """
    execute_query(query, (name, email, password_hash, role))

    # Get the newly created user
    return get_user_by_email(email)


def get_all_users():
    """
    Get all users.

    Returns:
        list of dicts with user data
    """
    query = """
        SELECT user_id, name, email, role, created_at
        FROM users
        ORDER BY created_at DESC
    """
    result = execute_query(query, fetch=True)
    return [
        {
            'user_id': row[0],
            'name': row[1],
            'email': row[2],
            'role': row[3],
            'created_at': row[4]
        }
        for row in result
    ]


def update_user_role(user_id, role):
    """
    Update user role.

    Args:
        user_id: User ID
        role: New role ('user' or 'admin')

    Returns:
        int: Number of affected rows
    """
    query = """
        UPDATE users
        SET role = %s
        WHERE user_id = %s
    """
    return execute_query(query, (role, user_id))


def delete_user(user_id):
    """
    Delete a user.

    Args:
        user_id: User ID

    Returns:
        int: Number of affected rows
    """
    query = """
        DELETE FROM users
        WHERE user_id = %s
    """
    return execute_query(query, (user_id,))
