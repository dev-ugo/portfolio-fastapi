"""
Routes d'authentification et d'inscription.

Ce module expose les endpoints pour :
- L'inscription d'un nouvel utilisateur
- La connexion
- La déconnexion
"""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from ...infrastructure.database.connection import get_db
from ...infrastructure.repositories.user_repository import UserRepository
from ...application.services.user_service import UserService
from ..schemas.user_schemas import UserRegisterRequest, UserResponse

# Créer le router pour les routes d'authentification
router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Inscription d'un nouvel utilisateur",
    description="Permet à un utilisateur de créer un compte avec email et mot de passe"
)
def register(
    user_data: UserRegisterRequest,
    db: Session = Depends(get_db)
) -> UserResponse:
    """
    Inscrit un nouvel utilisateur.
    
    Args:
        user_data: Données d'inscription (email et mot de passe)
        db: Session de base de données injectée par FastAPI
        
    Returns:
        UserResponse: Informations de l'utilisateur créé
        
    Raises:
        HTTPException 400: Si l'email est déjà utilisé
        HTTPException 422: Si les données sont invalides
    """
    # Créer les dépendances (Repository et Service)
    user_repository = UserRepository(db)
    user_service = UserService(user_repository)
    
    # Appeler le service pour inscrire l'utilisateur
    user = user_service.register_user(
        email=user_data.email,
        password=user_data.password
    )
    
    # Retourner la réponse
    return UserResponse(
        id=user.id,
        email=user.email,
        is_active=user.is_active,
        created_at=user.created_at
    )
