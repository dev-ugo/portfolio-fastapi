# Commandes utilisées lors du projet 

## Créer un environnement virtuel Python
python -m venv .venv
## Activer l'environnement virtuel (PowerShell)
.\.venv\Scripts\Activate.ps1  
## Vérifier si il est active 
Get-Command python
## Désactiver l'environnement virtuel

pip install "fastapi[standard]"
fastapi dev main.py