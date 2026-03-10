# Utilisez une image Python légère officielle
FROM python:3.9-slim

# Installez ffmpeg, qui est nécessaire pour yt-dlp (fusion audio/vidéo)
RUN apt-get update && \
    apt-get install -y --no-install-recommends ffmpeg && \
    rm -rf /var/lib/apt/lists/*

# Définissez le répertoire de travail pour les scripts
WORKDIR /app

# Copiez le fichier de configuration et installez yt-dlp
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiez le script de téléchargement
COPY download.py .

# Définissez le répertoire par défaut pour l'exécution.
# Nous allons monter le volume de l'hôte ici.
WORKDIR /downloads

# Le point d'entrée exécutera le script python
ENTRYPOINT ["python", "/app/download.py"]
