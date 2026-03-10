#!/usr/bin/env bash

# Feedback Neuroergonomique pour le Suivi d'Avancement
# Ce script nettoie le terminal et offre une vue claire, "reposante" et mise à jour de la progression.

# Nettoie l'écran pour réduire la charge cognitive (neuroergonomie)
clear
echo "================================================="
echo "   📺 SUIVI DE TÉLÉCHARGEMENT (Neuroergonomique) "
echo "================================================="
echo "Détendez-vous, on s'occupe de tout."
echo "Le script gère automatiquement les coupures réseau."
echo "Appuyez sur 'Ctrl + C' pour quitter cet écran (le téléchargement continuera en fond)."
echo "================================================="
echo ""

# Affiche les logs avec un tail continu, ce qui donne un retour visuel direct de l'avancée
docker logs -f --tail 20 yt-live-downloader
