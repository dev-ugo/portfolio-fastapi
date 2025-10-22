"""
Schémas Pydantic pour les requêtes et réponses liées aux utilisateurs.

Ces schémas définissent la structure des données pour la validation
des entrées et la sérialisation des sorties de l'API.
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class UserRegisterRequest(BaseModel):
    """
    Schéma pour la requête d'inscription d'un utilisateur.
    
    Attributes:
        email: Adresse email de l'utilisateur (doit être valide)
        password: Mot de passe (minimum 8 caractères)
    """
    email: EmailStr
    password: str = Field(
        ...,
        min_length=8,
        description="Mot de passe (minimum 8 caractères)"
    )


class UserResponse(BaseModel):
    """
    Schéma pour la réponse contenant les informations d'un utilisateur.
    
    Attributes:
        id: Identifiant unique de l'utilisateur
        email: Adresse email de l'utilisateur
        is_active: Statut d'activation du compte
        created_at: Date de création du compte
    """
    id: int
    email: str
    is_active: bool
    created_at: datetime
    
    class Config:
        """Configuration Pydantic."""
        from_attributes = True  # Permet la conversion depuis des objets ORM
