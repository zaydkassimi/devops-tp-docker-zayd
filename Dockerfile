# Image de base : distribution Linux legere avec Python installe
FROM python:3.11-slim

# Dossier de travail de l'application
WORKDIR /app

# Installation des dependances Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code de l'application
COPY app.py .

# Port expose par l'application Flask
EXPOSE 5000

# Commande de demarrage de l'application
CMD ["python", "app.py"]
