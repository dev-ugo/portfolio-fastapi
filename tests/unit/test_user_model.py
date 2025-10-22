"""
Tests unitaires pour le modèle User.

Ces tests vérifient le comportement du modèle de domaine User.
"""
import pytest
from src.domain.models.user import User


class TestUserModel:
    """Tests pour le modèle de domaine User."""
    
    def test_create_user_with_valid_data(self):
        """Test : Créer un utilisateur avec des données valides."""
        # Arrange & Act
        user = User(
            email="test@example.com",
            hashed_password="$2b$12$hashedpassword"
        )
        
        # Assert
        assert user.email == "test@example.com"
        assert user.hashed_password == "$2b$12$hashedpassword"
        assert user.is_active is True
        assert user.id is None
    
    def test_create_user_with_invalid_email_raises_error(self):
        """Test : Créer un utilisateur avec un email invalide lève une erreur."""
        # Arrange, Act & Assert
        with pytest.raises(ValueError, match="Email invalide"):
            User(
                email="invalid-email",
                hashed_password="$2b$12$hashedpassword"
            )
    
    def test_create_user_with_empty_email_raises_error(self):
        """Test : Créer un utilisateur avec un email vide lève une erreur."""
        # Arrange, Act & Assert
        with pytest.raises(ValueError, match="Email invalide"):
            User(
                email="",
                hashed_password="$2b$12$hashedpassword"
            )
    
    def test_create_user_with_empty_password_raises_error(self):
        """Test : Créer un utilisateur avec un mot de passe vide lève une erreur."""
        # Arrange, Act & Assert
        with pytest.raises(ValueError, match="Le mot de passe hashé est requis"):
            User(
                email="test@example.com",
                hashed_password=""
            )
    
    def test_user_is_active_by_default(self):
        """Test : Un utilisateur est actif par défaut."""
        # Arrange & Act
        user = User(
            email="test@example.com",
            hashed_password="$2b$12$hashedpassword"
        )
        
        # Assert
        assert user.is_active is True
