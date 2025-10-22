"""
Point d'entrée principal de l'application Portfolio Tracker.

Ce fichier configure et lance l'application FastAPI avec toutes ses routes.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Configuration de l'application FastAPI
app = FastAPI(
    title="Portfolio Tracker API",
    description="API REST pour le suivi de portefeuilles boursiers",
    version="1.0.0"
)

# Configuration CORS pour permettre les requêtes depuis le frontend React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # URL du frontend React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    """
    Endpoint de base pour vérifier que l'API fonctionne.
    
    Returns:
        dict: Message de bienvenue
    """
    return {
        "message": "Bienvenue sur Portfolio Tracker API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
def health_check():
    """
    Endpoint de health check pour vérifier l'état de l'application.
    
    Returns:
        dict: Status de l'application
    """
    return {"status": "healthy"}

