"""
Tests unitaires pour les utilitaires de sécurité des mots de passe.

Ces tests vérifient le hashing et la vérification des mots de passe.
"""
import pytest
from src.infrastructure.security.password import hash_password, verify_password


class TestPasswordSecurity:
    """Tests pour les fonctions de sécurité des mots de passe."""
    
    def test_hash_password_returns_different_hash(self):
        """Test : Le hash d'un mot de passe est différent du mot de passe original."""
        # Arrange
        password = "mySecurePassword123"
        
        # Act
        hashed = hash_password(password)
        
        # Assert
        assert hashed != password
        assert hashed.startswith("$2b$")  # bcrypt hash prefix
    
    def test_hash_same_password_twice_gives_different_hashes(self):
        """Test : Hasher le même mot de passe deux fois donne des hash différents (salt)."""
        # Arrange
        password = "mySecurePassword123"
        
        # Act
        hash1 = hash_password(password)
        hash2 = hash_password(password)
        
        # Assert
        assert hash1 != hash2
    
    def test_verify_password_with_correct_password_returns_true(self):
        """Test : Vérifier un mot de passe correct retourne True."""
        # Arrange
        password = "mySecurePassword123"
        hashed = hash_password(password)
        
        # Act
        result = verify_password(password, hashed)
        
        # Assert
        assert result is True
    
    def test_verify_password_with_incorrect_password_returns_false(self):
        """Test : Vérifier un mot de passe incorrect retourne False."""
        # Arrange
        password = "mySecurePassword123"
        wrong_password = "wrongPassword456"
        hashed = hash_password(password)
        
        # Act
        result = verify_password(wrong_password, hashed)
        
        # Assert
        assert result is False
    
    def test_verify_password_is_case_sensitive(self):
        """Test : La vérification du mot de passe est sensible à la casse."""
        # Arrange
        password = "MyPassword123"
        hashed = hash_password(password)
        
        # Act
        result = verify_password("mypassword123", hashed)
        
        # Assert
        assert result is False
