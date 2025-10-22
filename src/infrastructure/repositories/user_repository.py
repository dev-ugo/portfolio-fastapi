"""
Repository pour la gestion de la persistence des utilisateurs.

Ce repository implémente le pattern Repository pour abstraire
l'accès aux données des utilisateurs.
"""
from sqlalchemy.orm import Session
from typing import Optional
from ..database.models import UserDB
from ...domain.models.user import User


class UserRepository:
    """
    Repository pour les opérations CRUD sur les utilisateurs.
    
    Attributes:
        db: Session SQLAlchemy pour les opérations de base de données
    """
    
    def __init__(self, db: Session):
        """
        Initialise le repository avec une session de base de données.
        
        Args:
            db: Session SQLAlchemy
        """
        self.db = db
    
    def get_by_email(self, email: str) -> Optional[User]:
        """
        Récupère un utilisateur par son email.
        
        Args:
            email: Adresse email de l'utilisateur
            
        Returns:
            Optional[User]: Utilisateur trouvé ou None
        """
        user_db = self.db.query(UserDB).filter(UserDB.email == email).first()
        if user_db:
            return self._to_domain(user_db)
        return None
    
    def get_by_id(self, user_id: int) -> Optional[User]:
        """
        Récupère un utilisateur par son ID.
        
        Args:
            user_id: Identifiant de l'utilisateur
            
        Returns:
            Optional[User]: Utilisateur trouvé ou None
        """
        user_db = self.db.query(UserDB).filter(UserDB.id == user_id).first()
        if user_db:
            return self._to_domain(user_db)
        return None
    
    def create(self, user: User) -> User:
        """
        Crée un nouvel utilisateur en base de données.
        
        Args:
            user: Objet User du domaine
            
        Returns:
            User: Utilisateur créé avec son ID
        """
        user_db = UserDB(
            email=user.email,
            hashed_password=user.hashed_password,
            is_active=user.is_active
        )
        self.db.add(user_db)
        self.db.commit()
        self.db.refresh(user_db)
        
        return self._to_domain(user_db)
    
    def _to_domain(self, user_db: UserDB) -> User:
        """
        Convertit un modèle SQLAlchemy en modèle de domaine.
        
        Args:
            user_db: Instance UserDB de SQLAlchemy
            
        Returns:
            User: Instance User du domaine
        """
        return User(
            id=user_db.id,
            email=user_db.email,
            hashed_password=user_db.hashed_password,
            is_active=user_db.is_active,
            created_at=user_db.created_at,
            updated_at=user_db.updated_at
        )
