"""
Modèle de domaine User.

Représente un utilisateur de l'application Portfolio Tracker.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class User:
    """
    Entité User représentant un utilisateur.
    
    Cette classe est un modèle de domaine pur, sans dépendance
    vers une technologie spécifique (ORM, base de données, etc.).
    
    Attributes:
        id: Identifiant unique de l'utilisateur
        email: Adresse email unique de l'utilisateur
        hashed_password: Mot de passe hashé
        created_at: Date de création du compte
        updated_at: Date de dernière mise à jour
        is_active: Indique si le compte est actif
    """
    email: str
    hashed_password: str
    id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    is_active: bool = True
    
    def __post_init__(self):
        """Valide les données après initialisation."""
        if not self.email or "@" not in self.email:
            raise ValueError("Email invalide")
        if not self.hashed_password:
            raise ValueError("Le mot de passe hashé est requis")
