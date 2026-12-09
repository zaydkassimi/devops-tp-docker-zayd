# TP DevOps Docker - Zayd Kassimi

Application Python (Flask) conteneurisée avec Docker et Docker Compose, connectée à une base de données PostgreSQL.

## Ce que j'ai fait

- Une application web Python (Flask) qui affiche un message de bienvenue et l'état de la connexion à la base de données.
- Un `Dockerfile` qui construit l'image de l'application à partir de Python.
- Un `docker-compose.yml` avec deux services : l'application (`zayd-app`) et la base de données (`zayd-db`).

## Structure

- `app.py` : code Python de l'application (Flask).
- `requirements.txt` : dépendances Python (Flask, psycopg2).
- `Dockerfile` : construction de l'image de l'application.
- `docker-compose.yml` : les deux services, application et base de données.
- `explication.txt` : explication détaillée de ce qui a été fait.

## Lancer le projet

```bash
docker compose up --build -d
docker compose ps
curl http://localhost:5000
```

Arrêter le projet :

```bash
docker compose down
```

## Résultat

L'application tourne dans Docker, avec sa base PostgreSQL. Voici ce que ça donne :

### La page de l'application

![Page d'accueil de l'application de Zayd](capture-app-docker.png)

La page d'accueil sur http://localhost:5000 : le message de bienvenue et "Base de données connectée", donc l'application communique bien avec PostgreSQL.

### Les conteneurs en cours d'exécution

![Conteneurs en cours d'exécution](capture-docker-ps.png)

Le résultat de `docker compose ps` : les deux conteneurs tournent, `zayd-app` et `zayd-db`, avec la base en état healthy.

### Les images Docker

![Images Docker](capture-docker-images.png)

Le résultat de `docker images` : l'image de l'application construite à partir du Dockerfile (`devops-tp-docker-zayd-zayd-app`, 222 Mo) et l'image `postgres:15-alpine` de la base de données.

## Auteur

Zayd Kassimi
