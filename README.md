# Portfolio Tracker - Backend

Application de suivi de portefeuilles boursiers avec architecture en couches et TDD.

## Architecture

Le projet suit une **architecture en couches (Layered Architecture)** :

```
src/
├── domain/         # Couche Domaine - Entités métier
├── application/    # Couche Application - Logique métier
├── infrastructure/ # Couche Infrastructure - Accès aux données
└── api/           # Couche API - Points d'entrée HTTP
```

### Principe de séparation des responsabilités

- **Domain** : Modèles de domaine purs, indépendants de toute technologie
- **Application** : Services métier qui orchestrent les opérations
- **Infrastructure** : Implémentation technique (DB, APIs externes)
- **API** : Routes FastAPI qui exposent les fonctionnalités

## Installation

### Prérequis

- Python 3.10+
- PostgreSQL 14+
- pip

### Configuration

1. Cloner le repository
2. Créer un environnement virtuel :
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

3. Installer les dépendances :
```bash
pip install -r requirements.txt
```

4. Copier `.env.example` vers `.env` et configurer les variables d'environnement

## Lancement

```bash
uvicorn main:app --reload
```

L'API sera accessible sur `http://localhost:8000`

Documentation interactive : `http://localhost:8000/docs`

## Tests

Le projet utilise **Test-Driven Development (TDD)**.

### Lancer tous les tests
```bash
pytest
```

### Lancer les tests unitaires uniquement
```bash
pytest -m unit
```

### Lancer les tests d'intégration uniquement
```bash
pytest -m integration
```

### Voir le coverage
```bash
pytest --cov=src --cov-report=html
```

## Structure du projet

```
portfolio_tracker/
├── src/                    # Code source
│   ├── domain/            # Entités métier
│   ├── application/       # Logique métier
│   ├── infrastructure/    # Accès données
│   └── api/              # Routes FastAPI
├── tests/                 # Tests
│   ├── unit/             # Tests unitaires
│   └── integration/      # Tests d'intégration
├── docs/                  # Documentation
├── main.py               # Point d'entrée
├── requirements.txt      # Dépendances
└── pytest.ini           # Configuration tests
```

## Méthodologie

- **Agile/Scrum** : Développement en sprints
- **TDD** : Tests écrits avant le code
- **Clean Code** : Principes SOLID et bonnes pratiques

## Technologies

- **Framework** : FastAPI
- **Base de données** : PostgreSQL
- **ORM** : SQLAlchemy
- **Tests** : Pytest
- **Authentification** : JWT + Google OAuth
