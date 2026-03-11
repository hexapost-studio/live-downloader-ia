#!/usr/bin/env bash

# Script pratique pour lancer l'interface web via Docker
# Aucune dépendance locale (sauf Docker) ne sera requise !

echo "==> Lancement de l'interface web Live Downloader IA via Docker Compose..."

# Lance le conteneur en arrière-plan (detached)
docker compose up -d --build

echo ""
echo "✅ C'est parti ! L'interface web est prête."
echo "👉 Ouvrez votre navigateur sur : http://localhost:5000"
echo "👉 Pour arrêter l'application : docker compose down"

# Feedback Neuroergonomique (Mac)
if [[ "$OSTYPE" == "darwin"* ]]; then
  osascript -e 'display notification "L'\''interface web est disponible sur le port 5000." with title "✅ Live Downloader Prêt" sound name "Glass"'
fi
