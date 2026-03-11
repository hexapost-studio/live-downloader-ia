FROM python:3.11-slim

# Installez ffmpeg, qui est nécessaire pour yt-dlp (fusion audio/vidéo)
RUN apt-get update && \
    apt-get install -y --no-install-recommends ffmpeg && \
    rm -rf /var/lib/apt/lists/*

# Définissez le répertoire de travail pour les scripts
WORKDIR /app

# Copiez le fichier de configuration et installez yt-dlp
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiez le script de téléchargement et l'application
COPY . .

# Le point d'entrée exécutera le serveur Flask
ENV FLASK_APP=app.py
ENTRYPOINT ["flask", "run", "--host=0.0.0.0"]
