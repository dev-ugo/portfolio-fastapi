# Portfolio Tracker (MVP)

## Quoi ?

Application permettant de suivre son portefeuille boursier. Ceci est la version
(MVP) **Minimum Viable Product**. Des améliorations pourront être faites dans le futur

## Pour qui ?

Cette application s'adresse aux investisseurs souhaitant suivre leurs performances

## Qu'est ce que l'utilisateur pourra faire ? (User Stories)

En tant qu'utilisateur, je peux
 - M'inscrire avec un e-mail et un mot de passe ou à l'aide d'un compte Google
 - Me connecter avec mon e-mail et mon mot de passe ou à l'aide de mon compte Google
 - Me déconnecter
 - Créer une position dans mon portefeuille (exemple : 2 actions Google avec prix moyen de 100$)
 - Rechercher un actif via son nom ou code ISIN
 - Modifier la valeur d'une postion (exemple : 2 actions Google -> 1 action Google)
 - Supprimer une position (exemple : 2 actions Google -> Ne détient plus Google)
 - Visualiser la valeur totale de mon portefeuille
 - Visualisation les positions détenues pour chaque actif sur une même page

## Vues de l'application

### Page d'accueil 

Page présentant l'application avec une section pour se connecter ou s'inscrire

### Page d'inscription 

Page contenant un formulaire pour s'inscrire (e-mail et mot de passe ou via Google)

### Page de connexion 

Page contenant un formulaire pour se connecter (e-mail et mot de passe ou via Google)

### Page profil

Page permettant de voir son profil, de modifier son mot de passe et de se déconnecter

### Page portefeuille

Page pour visualiser son portefeuille
 - Valeur totale du portefeuille
 - Chaque position du portefeuille
 - Barre de recherche d'un actif avec possibilité de cliquer dessus 

### Page ajout d'une position

Page permettant d'ajouter une position à son portefeuille

## Stack du projet

### Backend

 - Python avec FastAPI
 - PostgreSQL
 - Google OAuth (Inscription et connexion avec Google)
 - Récupération des actifs via une API (exemple : Yahoo Finance API)

### Frontend 

 - React

### Gestion de projet
 
 - Jira

## Données du projet

Pour cette application on devra créer plusieurs tables de données : 

 - Utilisateur
 - Position 
 - Actif

## Architecture du projet 

Pour bien comprendre, je vais définir ce qu'est l'architecture d'une application web dans ce cas :

L'architecture d'une application web est la structure fondamentale qui définit comment
les différents composants de l'application interagissent pour les réaliser les tâches
de l'application

C'est la feuille de route pour le développement, en organisant les éléments comme le client, le 
serveur, les bases de données et les API, afin de créer une application structurée et performante

### Composants clés d'une architecture 

 - **Client** : partie de l'application avec laquelle l'utilisateur interagit via généralement
   un navigateur web. Il envoie les requêtes au serveur et affiche les réponses

 - **Serveur** : Il reçoit les requêtes du client, traite les données, exécute la
   logique de l'application et renvoie une réponse (souvent en HTML ou au format JSON)

 - **Base de données** : Endroit oû les données de l'application sont stockées
   de manière persistantes

 - **API** (Application Programming Interface) : Elles permettent aux différents
   composants de l'application ou à des applications différentes de communiquer
   entre eux 

### Types d'architectures courants

 - **Monolithique** : Architecture où tous les composants (UI, logique, accès aux données)
   sont regroupées en une seule application. Plus simple au début mais peut devenir
   complèxe à gérer à mesure que l'application grandit

 - **Microservices** : L'application est décomposée en petits services indépendants
   qui communiquent entre eux via des API. C'est une approche flexible
   et scalable, surtout adapté aux applications cloud-native

 - **Architecture en couches (ou tiered)** : Application organisée en niveaux logiques
   séparés, comme la couche de présentation (client), la couche de logique métier et la
   couche de données (base de données). Cette séparation facilite la maintenance et 
   le développement

### Importance de choisir la bonne architecture

 - **Performance** : Une architecture bien conçue peut améliorer la vitesse et la
   réactivité de l'application

 - **Scalabilité** : Elle détermine la capacité de l'application à gérer une 
   charges d'utilisateurs croissante

 - **Maintenance** : Une bonne architecture facilite la maintenance, les mises à
   jours et l'ajout de nouvelles fonctionnalités

 - **Coût** : Le choix de l'architecture a un impact direct sur les coûts de 
   développement et d'exploitation

Pour cette application, je vais opter pour une **architecture en couches**, ce qui
me permettra de comprendre comment la mettre en place et me faire progresser
dans le développement

(Schéma de l'architecture à venir)

## Méthodologie de travail

### Méthodologie de gestion de projet

Pour ce projet, je vais opter pour une **méthodologie Agile (Scrum)** : Favorise la flexibilité et l'adaptation
aux changements en divisant le projet en petits cycles (sprints) pour livrer de la valeur progressivement.

Je vais devoir **prioriser les fonctionnalités** en les classant par ordre d'importance pour me concentrer
sur celles qui apportent le plus de valeur à l'utilisateur

### Pratiques de développement

 - **Test-Driven Development (TDD)** : Ecrire les tests avant le code pour assurer la qualité
 - **Valider les entrées utilisateurs** : Valider les entrées utilisateurs côté serveur pour prévenir les vulnérabilités