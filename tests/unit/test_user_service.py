"""
Tests unitaires pour le service UserService.

Ces tests vérifient la logique métier d'inscription des utilisateurs.
"""
import pytest
from unittest.mock import Mock, MagicMock
from fastapi import HTTPException

from src.application.services.user_service import UserService
from src.domain.models.user import User
from src.infrastructure.security.password import verify_password


class TestUserService:
    """Tests pour le service d'inscription des utilisateurs."""
    
    def test_register_user_with_valid_data_creates_user(self):
        """Test : Inscrire un utilisateur avec des données valides crée l'utilisateur."""
        # Arrange
        mock_repository = Mock()
        mock_repository.get_by_email.return_value = None  # Email n'existe pas
        mock_repository.create.return_value = User(
            id=1,
            email="newuser@example.com",
            hashed_password="$2b$12$hashed",
            is_active=True
        )
        
        service = UserService(mock_repository)
        
        # Act
        user = service.register_user("newuser@example.com", "password123")
        
        # Assert
        assert user.id == 1
        assert user.email == "newuser@example.com"
        assert user.is_active is True
        mock_repository.get_by_email.assert_called_once_with("newuser@example.com")
        mock_repository.create.assert_called_once()
    
    def test_register_user_hashes_password(self):
        """Test : L'inscription d'un utilisateur hash le mot de passe."""
        # Arrange
        mock_repository = Mock()
        mock_repository.get_by_email.return_value = None
        
        created_user = None
        def capture_user(user):
            nonlocal created_user
            created_user = user
            user.id = 1
            return user
        
        mock_repository.create.side_effect = capture_user
        service = UserService(mock_repository)
        
        # Act
        plain_password = "mySecurePassword123"
        user = service.register_user("test@example.com", plain_password)
        
        # Assert
        assert created_user is not None
        assert created_user.hashed_password != plain_password
        assert verify_password(plain_password, created_user.hashed_password)
    
    def test_register_user_with_existing_email_raises_exception(self):
        """Test : Inscrire un utilisateur avec un email existant lève une exception."""
        # Arrange
        mock_repository = Mock()
        existing_user = User(
            id=1,
            email="existing@example.com",
            hashed_password="$2b$12$hashed",
            is_active=True
        )
        mock_repository.get_by_email.return_value = existing_user
        
        service = UserService(mock_repository)
        
        # Act & Assert
        with pytest.raises(HTTPException) as exc_info:
            service.register_user("existing@example.com", "password123")
        
        assert exc_info.value.status_code == 400
        assert "existe déjà" in exc_info.value.detail
        mock_repository.create.assert_not_called()
    
    def test_register_user_sets_is_active_to_true(self):
        """Test : L'inscription d'un utilisateur définit is_active à True."""
        # Arrange
        mock_repository = Mock()
        mock_repository.get_by_email.return_value = None
        
        created_user = None
        def capture_user(user):
            nonlocal created_user
            created_user = user
            user.id = 1
            return user
        
        mock_repository.create.side_effect = capture_user
        service = UserService(mock_repository)
        
        # Act
        service.register_user("test@example.com", "password123")
        
        # Assert
        assert created_user.is_active is True
