# 🎥 Live Downloader IA (NotebookLM Optimized)

Un téléchargeur Dockerisé ultra-résilient basé sur `yt-dlp` et `FFmpeg`.
Spécifiquement conçu pour l'archivage de lives très longs (12h+) et l'ingestion par les LLMs comme **NotebookLM** de Google.

---

## 🚀 Fonctionnalités Clés

- **Zéro Dépendance Locale** : Nécessite uniquement Docker. Ne pollue pas le système hôte.
- **Acquisition Résiliente** : Reprise sur coupure (`--continue`), flux Mpeg-TS anti-corruption (`--hls-use-mpegts`), et retries infinis avec *Exponential Backoff*.
- **Anti-Ban** : Rotation de `User-Agent`, spoofing d'en-têtes modernes, et *sleeps* aléatoires intra-requêtes pour éviter les blocages CDN.
- **Profil NotebookLM** : Mode spécial générant un son audio 64k ultra-léger et téléchargeant les sous-titres automatiques `.vtt` pour une ingestion IA instantanée.
- **Feedback "Neuroergonomique"** : 
  - Scripts s'exécutant en tâche de fond (Docker Compose Detached).
  - Script `monitor.sh` pour surveiller proprement la progression sans surcharge cognitive.
  - Notification macOS silencieuse en fin de processus.

---

## 🛠 Installation

1. Clonez ce dépôt.
2. Assurez-vous d'avoir [Docker](https://www.docker.com/) installé.
3. Rendez les scripts exécutables :
```bash
chmod +x docker-run.sh monitor.sh
```

---

## 💻 Utilisation

### Lancement Rapide

Vous voulez juste lancer et oublier ?
```bash
./docker-run.sh "LE_LIEN_YOUTUBE"
```
*Générera par défaut un fichier .mp4 720p maximum en préservant le meilleur son possible.*

### Options Avancées (Modularité)

Vous pouvez surcharger le comportement du script via le paramètre `--type` :

1. **Le profil NotebookLM (Extraction Voix + Texte Automatique)**
   ```bash
   ./docker-run.sh --type notebooklm "LE_LIEN"
   ```
2. **Vidéo Classique (Non-Live / VOD)**
   ```bash
   ./docker-run.sh --type vod "LE_LIEN"
   ```
3. **Audio Uniquement (Haute Qualité)**
   ```bash
   ./docker-run.sh --type audio "LE_LIEN"
   ```

### Interface Utilisateur (Neuroergonomie)

Une fois le téléchargement lancé en tâche de fond :
- **Pour le surveiller avec un écran de repos :** `./monitor.sh`
- **Pour stopper proprement le moteur de téléchargement :** `docker compose down`

---

## 🔒 Authentification & Cookies

Certains flux sont limités en âge ou privés.
Déposez simplement un fichier texte nommé `cookies.txt` à la racine de l'outil (exporté depuis votre navigateur habituel via une extension comme *Get cookies.txt*). Le conteneur Docker le détectera et s'en servira automatiquement.
