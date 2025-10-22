"""
Tests d'intégration pour les endpoints d'authentification.

Ces tests vérifient le bon fonctionnement de l'API d'inscription
en testant l'intégration complète de toutes les couches.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from main import app
from src.infrastructure.database.models import Base
from src.infrastructure.database.connection import get_db


# Configuration de la base de données de test en mémoire
SQLALCHEMY_TEST_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_TEST_DATABASE_URL,
    connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture
def test_db():
    """
    Fixture qui crée une base de données de test fraîche pour chaque test.
    """
    # Créer les tables
    Base.metadata.create_all(bind=engine)
    
    yield
    
    # Supprimer les tables après le test
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client(test_db):
    """
    Fixture qui fournit un client de test FastAPI avec une DB de test.
    """
    def override_get_db():
        try:
            db = TestingSessionLocal()
            yield db
        finally:
            db.close()
    
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as test_client:
        yield test_client
    
    app.dependency_overrides.clear()


class TestAuthEndpoints:
    """Tests d'intégration pour les endpoints d'authentification."""
    
    def test_register_new_user_returns_201(self, client):
        """Test : Inscrire un nouvel utilisateur retourne 201."""
        # Arrange
        user_data = {
            "email": "newuser@example.com",
            "password": "securePassword123"
        }
        
        # Act
        response = client.post("/auth/register", json=user_data)
        
        # Assert
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == "newuser@example.com"
        assert data["is_active"] is True
        assert "id" in data
        assert "created_at" in data
        assert "password" not in data  # Le mot de passe ne doit pas être retourné
    
    def test_register_with_invalid_email_returns_422(self, client):
        """Test : Inscrire avec un email invalide retourne 422."""
        # Arrange
        user_data = {
            "email": "invalid-email",
            "password": "securePassword123"
        }
        
        # Act
        response = client.post("/auth/register", json=user_data)
        
        # Assert
        assert response.status_code == 422
    
    def test_register_with_short_password_returns_422(self, client):
        """Test : Inscrire avec un mot de passe trop court retourne 422."""
        # Arrange
        user_data = {
            "email": "user@example.com",
            "password": "short"  # Moins de 8 caractères
        }
        
        # Act
        response = client.post("/auth/register", json=user_data)
        
        # Assert
        assert response.status_code == 422
    
    def test_register_with_existing_email_returns_400(self, client):
        """Test : Inscrire avec un email existant retourne 400."""
        # Arrange
        user_data = {
            "email": "existing@example.com",
            "password": "securePassword123"
        }
        
        # Premier utilisateur
        client.post("/auth/register", json=user_data)
        
        # Act - Tenter de créer un deuxième utilisateur avec le même email
        response = client.post("/auth/register", json=user_data)
        
        # Assert
        assert response.status_code == 400
        assert "existe déjà" in response.json()["detail"]
    
    def test_register_without_email_returns_422(self, client):
        """Test : Inscrire sans email retourne 422."""
        # Arrange
        user_data = {
            "password": "securePassword123"
        }
        
        # Act
        response = client.post("/auth/register", json=user_data)
        
        # Assert
        assert response.status_code == 422
    
    def test_register_without_password_returns_422(self, client):
        """Test : Inscrire sans mot de passe retourne 422."""
        # Arrange
        user_data = {
            "email": "user@example.com"
        }
        
        # Act
        response = client.post("/auth/register", json=user_data)
        
        # Assert
        assert response.status_code == 422
