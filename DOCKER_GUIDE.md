# Docker Guide (Start to End)

This guide is for Windows + Docker Desktop.

## Prerequisites

1. Docker Desktop is installed.
2. Docker Desktop is running.
3. Your project folder contains:
   - app.py
   - docker-compose.yml
   - Dockerfile
   - spotify_tracks.csv
   - knn_recommender.pkl

## Step 1: Open terminal in the correct location

### Method A: Open terminal inside project folder

Go to:

C:\Users\karti\OneDrive\Desktop\All desktop apps\Spotify\Spotify_Recomender

Then run:

docker compose up --build

### Method B: Open terminal in parent folder

If your terminal is at:

C:\Users\karti\OneDrive\Desktop\All desktop apps\Spotify

Run:

docker compose -f .\Spotify_Recomender\docker-compose.yml up --build

## Step 2: Wait for startup

Successful startup looks like this in logs:

- Dataset loaded from spotify_tracks.csv
- Fresh KNN model trained
- Gunicorn ready and listening on port 5000

## Step 3: Open the application

Open:

http://localhost:5000

## Step 4: Use the app

1. Search a song.
2. Select result.
3. Click Get Recommendations.

## Step 5: Stop the app safely

1. Press Ctrl+C in the terminal.
2. Run compose down.

From project folder:

docker compose down

From parent folder:

docker compose -f .\Spotify_Recomender\docker-compose.yml down

## Daily commands

Start existing container:

docker compose up

Rebuild after dependency changes:

docker compose up --build

Run in detached mode:

docker compose up -d

See logs:

docker compose logs -f

See running containers:

docker ps

## Troubleshooting

## Error: no configuration file provided: not found

Reason: Terminal is not in the project folder.

Fix:

1. Change directory to project folder and run docker compose up --build.
2. Or use the explicit file command:
   docker compose -f .\Spotify_Recomender\docker-compose.yml up --build

## Error: port is already allocated

Fix:

1. Edit docker-compose.yml.
2. Change ports from 5000:5000 to 8080:5000.
3. Start again and open http://localhost:8080.

## Model pickle loading warning

Message about KNNRecommender pickle can appear.

This is okay in your app because it automatically trains a fresh model from spotify_tracks.csv.

## Full reset (if needed)

From project folder:

docker compose down -v

docker system prune

docker compose up --build

Use full reset only when containers/images become inconsistent.
