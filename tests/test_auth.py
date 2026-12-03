"""
Tests for authentication module.
"""

import pytest
from unittest.mock import patch, MagicMock

# Test data (matches new schema: user_id, name, email, password_hash, role)
TEST_USER = {
    'user_id': 1,
    'name': 'Test User',
    'email': 'test@example.com',
    'password_hash': '$2b$12$TestHash1234567890123456789012345678901234567890',
    'role': 'user'
}


class TestHashPassword:
    """Tests for password hashing."""

    def test_hash_password_returns_string(self):
        """Hash should return a string."""
        from auth.hashing import hash_password
        result = hash_password("testpassword123")
        assert isinstance(result, str)
        assert len(result) > 0

    def test_hash_password_is_unique(self):
        """Same password should produce different hashes."""
        from auth.hashing import hash_password
        hash1 = hash_password("testpassword123")
        hash2 = hash_password("testpassword123")
        assert hash1 != hash2

    def test_verify_password_correct(self):
        """Verify should return True for correct password."""
        from auth.hashing import hash_password, verify_password
        password = "testpassword123"
        password_hash = hash_password(password)
        assert verify_password(password, password_hash) is True

    def test_verify_password_incorrect(self):
        """Verify should return False for incorrect password."""
        from auth.hashing import hash_password, verify_password
        password_hash = hash_password("correctpassword")
        assert verify_password("wrongpassword", password_hash) is False


class TestAuthService:
    """Tests for authentication service."""

    @patch('auth.service.get_user_by_email')
    def test_login_success(self, mock_get_user):
        """Successful login returns user data."""
        from auth.hashing import hash_password
        from auth.service import login_user

        mock_user = TEST_USER.copy()
        mock_user['password_hash'] = hash_password("password123")
        mock_get_user.return_value = mock_user

        user = login_user("test@example.com", "password123")
        assert user['email'] == "test@example.com"
        assert user['role'] == "user"

    @patch('auth.service.get_user_by_email')
    def test_login_invalid_password(self, mock_get_user):
        """Invalid password raises ValueError."""
        from auth.hashing import hash_password
        from auth.service import login_user

        mock_user = TEST_USER.copy()
        mock_user['password_hash'] = hash_password("password123")
        mock_get_user.return_value = mock_user

        with pytest.raises(ValueError):
            login_user("test@example.com", "wrongpassword")

    @patch('auth.service.get_user_by_email')
    def test_login_user_not_found(self, mock_get_user):
        """Non-existent user raises ValueError."""
        from auth.service import login_user

        mock_get_user.return_value = None

        with pytest.raises(ValueError):
            login_user("nonexistent@example.com", "password123")

    @patch('auth.service.get_user_by_email')
    def test_register_success(self, mock_get_email):
        """Successful registration returns user data."""
        from auth.service import register_user

        mock_get_email.return_value = None

        with patch('auth.service.create_user') as mock_create:
            mock_create.return_value = {
                'user_id': 1,
                'name': 'New User',
                'email': 'new@example.com',
                'role': 'user'
            }
            user = register_user("New User", "new@example.com", "password123")
            assert user['email'] == "new@example.com"


class TestGuards:
    """Tests for role-based access guards."""

    def test_check_admin_admin_user(self):
        """Admin user should pass admin check."""
        from auth.guards import check_admin
        admin_user = {'name': 'Admin', 'role': 'admin'}
        assert check_admin(admin_user) is True

    def test_check_admin_regular_user(self):
        """Regular user should fail admin check."""
        from auth.guards import check_admin
        regular_user = {'name': 'User', 'role': 'user'}
        assert check_admin(regular_user) is False

    def test_check_admin_no_user(self):
        """No user should fail admin check."""
        from auth.guards import check_admin
        assert check_admin(None) is False

    def test_check_active_active_user(self):
        """Active user should pass active check."""
        from auth.guards import check_active
        active_user = {'name': 'User', 'is_active': True}
        assert check_active(active_user) is True

    def test_check_active_inactive_user(self):
        """Inactive user should fail active check."""
        from auth.guards import check_active
        inactive_user = {'name': 'User', 'is_active': False}
        assert check_active(inactive_user) is False
