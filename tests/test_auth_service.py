"""Test suite per UserService."""

import pytest

from src.exceptions import (
    InvalidCredentialsError,
    InvalidPasswordError,
    UserAlreadyExistsError,
    UserNotFoundError,
)
from src.services.user_service import UserService


class TestUserService:
    """Test della classe UserService."""

    def test_register_success(self, client):
        """Test: registrazione valida."""
        user = UserService.register(
            username="testuser",
            email="test@example.com",
            password="SecurePassword123"
        )

        assert user.id is not None
        assert user.username == "testuser"
        assert user.email == "test@example.com"

    def test_register_duplicate_email(self, client):
        """Test: registrazione con email duplicata."""
        # Primo user — ok
        UserService.register(
            username="user1",
            email="duplicate@example.com",
            password="SecurePassword123"
        )

        # Secondo user — stesso email — deve fallire
        with pytest.raises(UserAlreadyExistsError):
            UserService.register(
                username="user2",
                email="duplicate@example.com",
                password="SecurePassword123"
            )

    def test_register_invalid_password(self, client):
        """Test: registrazione con password non valida."""
        with pytest.raises(InvalidPasswordError):
            UserService.register(
                username="testuser",
                email="test@example.com",
                password="short"  # Troppo corta
            )

    def test_login_success(self, client):
        """Test: login valido."""
        # Crea un user
        UserService.register(
            username="testuser",
            email="login@example.com",
            password="SecurePassword123"
        )

        # Login con credenziali corrette
        user = UserService.login(
            email="login@example.com",
            password="SecurePassword123"
        )

        assert user.email == "login@example.com"

    def test_login_invalid_credentials(self, client):
        """Test: login con credenziali sbagliate."""
        # Crea un user
        UserService.register(
            username="testuser",
            email="login@example.com",
            password="SecurePassword123"
        )

        # Login con password sbagliata
        with pytest.raises(InvalidCredentialsError):
            UserService.login(
                email="login@example.com",
                password="WrongPassword123"
            )

    def test_get_user_success(self, client):
        """Test: get_user valido."""
        # Crea un user
        created_user = UserService.register(
            username="testuser",
            email="getuser@example.com",
            password="SecurePassword123"
        )

        # Recupera lo user
        user = UserService.get_user(created_user.id)

        assert user.id == created_user.id
        assert user.username == "testuser"

    def test_get_user_not_found(self, client):
        """Test: get_user con ID inesistente."""
        with pytest.raises(UserNotFoundError):
            UserService.get_user(9999)
