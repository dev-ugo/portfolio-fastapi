"""
Configuration globale pour pytest.

Ce fichier contient les fixtures et configurations partagées
entre tous les tests.
"""
import pytest
import sys
from pathlib import Path

# Ajouter le répertoire racine au PYTHONPATH
root_dir = Path(__file__).parent
sys.path.insert(0, str(root_dir))
