"""
Service pour la gestion des utilisateurs.

Ce service implémente la logique métier liée aux utilisateurs,
notamment l'inscription et l'authentification.
"""
from ...domain.models.user import User
from ...infrastructure.repositories.user_repository import UserRepository
from ...infrastructure.security.password import hash_password
from fastapi import HTTPException, status


class UserService:
    """
    Service applicatif pour la gestion des utilisateurs.
    
    Attributes:
        user_repository: Repository pour l'accès aux données des utilisateurs
    """
    
    def __init__(self, user_repository: UserRepository):
        """
        Initialise le service avec son repository.
        
        Args:
            user_repository: Repository des utilisateurs
        """
        self.user_repository = user_repository
    
    def register_user(self, email: str, password: str) -> User:
        """
        Inscrit un nouvel utilisateur.
        
        Cette méthode :
        1. Vérifie que l'email n'est pas déjà utilisé
        2. Hash le mot de passe
        3. Crée l'utilisateur en base de données
        
        Args:
            email: Adresse email de l'utilisateur
            password: Mot de passe en clair
            
        Returns:
            User: Utilisateur créé
            
        Raises:
            HTTPException: Si l'email est déjà utilisé (400)
        """
        # Vérifier si l'email existe déjà
        existing_user = self.user_repository.get_by_email(email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Un utilisateur avec cet email existe déjà"
            )
        
        # Hasher le mot de passe
        hashed_password = hash_password(password)
        
        # Créer l'utilisateur
        user = User(
            email=email,
            hashed_password=hashed_password,
            is_active=True
        )
        
        # Persister en base de données
        created_user = self.user_repository.create(user)
        
        return created_user
