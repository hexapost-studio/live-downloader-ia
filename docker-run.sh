#!/usr/bin/env bash

# Script pratique pour lancer le téléchargement via Docker
# Aucune dépendance locale (sauf Docker) ne sera requise !

VIDEO_URL=""
VIDEO_TYPE="live"
VIDEO_FORMAT=""

# Simple argument parsing
while [[ "$#" -gt 0 ]]; do
    case $1 in
        --type) VIDEO_TYPE="$2"; shift ;;
        --format) VIDEO_FORMAT="$2"; shift ;;
        *) VIDEO_URL="$1" ;; # Positional argument is the URL
    esac
    shift
done

if [ -z "$VIDEO_URL" ]; then
  echo "Usage: ./docker-run.sh [OPTIONS] \"URL_DE_LA_VIDEO\""
  echo ""
  echo "Options additionnelles:"
  echo "  --type <live|vod|audio|notebooklm>   (Défaut: live. Adapte la stratégie)"
  echo "  --format \"<format_ytdlp>\" (Surcharge le format vidéo manuel)"
  echo ""
  echo "Exemples:"
  echo "  Live robuste : ./docker-run.sh \"URL\""
  echo "  Pour l'IA    : ./docker-run.sh --type notebooklm \"URL\" (Extrait texte + Audio 64k)"
  echo "  Audio seul   : ./docker-run.sh --type audio \"URL\""
  exit 1
fi

echo "==> Style de téléchargement sélectionné : $VIDEO_TYPE"
echo "==> Lancement du téléchargement en arrière-plan via Docker Compose..."

# Export variables for docker-compose to pick them up
export VIDEO_URL="$VIDEO_URL"
export VIDEO_TYPE="$VIDEO_TYPE"
export VIDEO_FORMAT="$VIDEO_FORMAT"

# Lance le conteneur en arrière-plan (detached)
docker compose up -d --build

echo ""
echo "✅ C'est parti ! Le téléchargement tourne en tâche de fond."
echo "👉 Pour voir l'avancement : ./monitor.sh"
echo "👉 Pour l'arrêter : docker compose down"

# Feedback Neuroergonomique : Notification macOS silencieuse en arrière-plan
if [[ "$OSTYPE" == "darwin"* ]]; then
  (
    # Attend que le docker se termine
    docker wait yt-live-downloader > /dev/null
    
    # Vérifie le code de retour
    EXIT_CODE=$(docker inspect yt-live-downloader --format='{{.State.ExitCode}}')
    
    if [ "$EXIT_CODE" -eq 0 ]; then
      osascript -e 'display notification "Vidéo téléchargée et sauvegardée avec succès sur le Mac !" with title "✅ Téléchargement Terminé" sound name "Glass"'
    else
      # Si on a stoppé volontairement avec docker compose down, ça renvoie 137 ou 143 souvent.
      if [ "$EXIT_CODE" -ne 137 ] && [ "$EXIT_CODE" -ne 143 ]; then
        osascript -e 'display notification "Le script a rencontré un problème." with title "⚠️ Erreur Downloader" sound name "Basso"'
      fi
    fi
  ) &
fi
