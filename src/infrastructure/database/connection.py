"""
Configuration de la connexion à la base de données PostgreSQL.

Gère la création de la session de base de données et la connexion.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator
import os
from dotenv import load_dotenv

# Charger les variables d'environnement avec encodage UTF-8
load_dotenv(encoding='utf-8')

# URL de connexion à PostgreSQL
DATABASE_URL = os.getenv(
    "DATABASE_URL",
)

# Créer le moteur SQLAlchemy
engine = create_engine(DATABASE_URL, echo=True)

# Créer la session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """
    Dépendance FastAPI pour obtenir une session de base de données.
    
    Yields:
        Session: Session SQLAlchemy
        
    Example:
        @app.get("/users")
        def get_users(db: Session = Depends(get_db)):
            return db.query(UserDB).all()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Initialise la base de données en créant toutes les tables.
    
    Cette fonction doit être appelée au démarrage de l'application
    pour créer les tables si elles n'existent pas.
    """
    from .models import Base
    Base.metadata.create_all(bind=engine)
