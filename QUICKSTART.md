# Quick Start Guide

## Using Docker (Easiest Method)

1. Open PowerShell in this folder
2. Make sure Docker Desktop is running
3. Run this command:
   ```
   docker-compose up --build
   ```
4. Wait for the build to complete
5. Open your browser to: http://localhost:5000
6. To stop: Press Ctrl+C and run `docker-compose down`

## Without Docker

1. Open PowerShell in this folder
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the app:
   ```
   python app.py
   ```
4. Open your browser to: http://localhost:5000

## Important Notes

⚠️ The current implementation uses sample data. You'll need to:
1. Replace the sample_songs in app.py with your actual dataset
2. Make sure the dataset matches what was used to train knn_recommender.pkl
3. Update the feature columns to match your dataset

## Need Help?

Check the full README.md for detailed instructions and troubleshooting.
