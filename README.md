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

## Auteur

Zayd Kassimi
