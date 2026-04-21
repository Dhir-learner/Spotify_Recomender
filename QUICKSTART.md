# Quick Start Guide (Windows + Docker)

## 1. Open Docker Desktop

1. Start Docker Desktop.
2. Wait until it shows Docker is running.

## 2. Open PowerShell

Use one of these two options.

### Option A: You are inside the project folder

Run from the folder that contains docker-compose.yml:

docker compose up --build

### Option B: You are in the parent folder

Run with explicit compose file path:

docker compose -f .\Spotify_Recomender\docker-compose.yml up --build

## 3. Open the app

Open this URL in browser:

http://localhost:5000

## 4. Stop the app

1. Press Ctrl+C in the same terminal.
2. Then run:

docker compose down

If you used Option B, run:

docker compose -f .\Spotify_Recomender\docker-compose.yml down

## 5. Start again later

Start without rebuilding:

docker compose up

If you changed code or dependencies, rebuild:

docker compose up --build

## Useful commands

View running containers:

docker ps

View logs:

docker compose logs -f

Clean up unused Docker resources (optional):

docker system prune

## Notes

1. If model loading from knn_recommender.pkl fails, your app rebuilds the KNN model from spotify_tracks.csv automatically.
2. If port 5000 is busy, change the host side in docker-compose.yml from 5000:5000 to 8080:5000 and open http://localhost:8080.
