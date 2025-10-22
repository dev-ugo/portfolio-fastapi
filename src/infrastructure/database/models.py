"""
Modèles SQLAlchemy pour la persistence des données.

Ces modèles définissent la structure des tables dans PostgreSQL.
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class UserDB(Base):
    """
    Modèle de base de données pour les utilisateurs.
    
    Attributes:
        id: Clé primaire auto-incrémentée
        email: Email unique de l'utilisateur
        hashed_password: Mot de passe hashé
        is_active: Statut d'activation du compte
        created_at: Timestamp de création
        updated_at: Timestamp de dernière modification
    """
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
