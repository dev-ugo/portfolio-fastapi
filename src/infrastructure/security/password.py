"""
Utilitaires pour la gestion sécurisée des mots de passe.

Implémentation légère utilisant la bibliothèque `bcrypt` directement.

Remarques : bcrypt a une limite de 72 octets pour le mot de passe. Nous
tronquons l'entrée à 72 octets avant le hash pour garantir un comportement
consistent et éviter des erreurs dans différents backends.
"""
from __future__ import annotations

import bcrypt
from typing import Any


def _normalize_password(password: str) -> bytes:
    """Encode et tronque le mot de passe à 72 octets (limite bcrypt).

    Args:
        password: mot de passe en clair

    Returns:
        bytes: mot de passe encodé et tronqué
    """
    if not isinstance(password, str):
        raise TypeError("password must be a str")
    b = password.encode("utf-8")
    if len(b) > 72:
        # bcrypt ignore/tronque au-delà de 72 octets ; effectuer explicitement
        b = b[:72]
    return b


def hash_password(password: str) -> str:
    """
    Hash un mot de passe en clair en utilisant bcrypt.

    Args:
        password: Mot de passe en clair

    Returns:
        str: Mot de passe hashé (utf-8)
    """
    pw = _normalize_password(password)
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(pw, salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Vérifie qu'un mot de passe correspond au hash bcrypt.

    Args:
        plain_password: Mot de passe en clair à vérifier
        hashed_password: Hash stocké (utf-8)

    Returns:
        bool: True si le mot de passe correspond, False sinon
    """
    pw = _normalize_password(plain_password)
    if isinstance(hashed_password, str):
        hashed_bytes = hashed_password.encode("utf-8")
    else:
        hashed_bytes = hashed_password  # assume bytes
    try:
        return bcrypt.checkpw(pw, hashed_bytes)
    except (ValueError, TypeError):
        return False
