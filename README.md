# 🎵 Spotify Song Recommendation System

A full-stack web application that provides AI-powered music recommendations using K-Nearest Neighbors (KNN) machine learning algorithm. Features a beautiful Spotify-inspired UI with real-time search and intelligent song recommendations.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-2.3.3-green)
![Docker](https://img.shields.io/badge/Docker-Ready-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Features

- 🤖 **AI-Powered Recommendations** - KNN algorithm trained on 6,300+ songs
- 🔍 **Smart Search** - Real-time autocomplete search with instant results
- 🎨 **Modern UI** - Beautiful, responsive Spotify-themed design
- 🐳 **Docker Ready** - One-command deployment with Docker Compose
- ⚡ **Fast & Efficient** - Optimized backend with Flask
- 📊 **Rich Dataset** - 6,300 tracks with genre, artist, popularity, and audio features

---

## 📁 Project Structure

```
spotify/
├── app.py                          # Flask backend server
├── spotify_tracks.csv              # Dataset (6,300 songs)
├── knn_recommender.pkl             # Trained KNN model
├── requirements.txt                # Python dependencies
├── Dockerfile                      # Docker image configuration
├── docker-compose.yml              # Docker Compose setup
├── templates/
│   └── index.html                  # Frontend HTML
├── static/
│   ├── css/
│   │   └── style.css              # Spotify-themed styles
│   └── js/
│       └── app.js                 # Frontend JavaScript logic
└── README.md                       # This file
```

---

## 🚀 Quick Start

### Option 1: Using Docker (Recommended)

**Prerequisites:**
- Docker Desktop installed and running

**Steps:**

1. **Clone or navigate to the project directory**
   ```powershell
  cd C:\Users\karti\OneDrive\Desktop\All desktop apps\Spotify\Spotify_Recomender
   ```

2. **Build and run with Docker Compose**
   ```powershell
  docker compose up --build
   ```

3. **Access the application**
   - Open your browser to: **http://localhost:5000**
   - The app will automatically load the dataset and train the model

4. **Stop the application**
   ```powershell
   # Press Ctrl+C in terminal, then:
  docker compose down
   ```

**To restart later (without rebuilding):**
```powershell
docker compose up
```

For a full start-to-end Docker walkthrough, see `DOCKER_GUIDE.md`.

---

### Option 2: Without Docker (Manual Setup)

**Prerequisites:**
- Python 3.11+ installed

**Steps:**

1. **Navigate to project directory**
   ```powershell
  cd C:\Users\karti\OneDrive\Desktop\All desktop apps\Spotify\Spotify_Recomender
   ```

2. **Create virtual environment (recommended)**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```powershell
   python app.py
   ```

5. **Access the application**
   - Open browser to: **http://localhost:5000**

---

## 🎮 How to Use

### Step 1: Search for a Song
Type any song name or artist in the search box. The autocomplete will show matching results instantly.

### Step 2: Select a Song
Click on a song from the dropdown results to select it.

### Step 3: Choose Number of Recommendations
Select how many recommendations you want (3, 5, 10, or 15 songs).

### Step 4: Get Recommendations
Click the **"Get Recommendations"** button.

### Step 5: Explore Results
Browse through AI-generated recommendations with similar musical characteristics!

---

## 🎯 Technical Details

### Dataset
- **Source**: `spotify_tracks.csv`
- **Size**: 6,300 tracks
- **Columns**:
  - `id` - Unique track identifier
  - `name` - Song name
  - `genre` - Music genre
  - `artists` - Artist name(s)
  - `album` - Album name
  - `popularity` - Popularity score (0-100)
  - `duration_ms` - Track duration in milliseconds
  - `explicit` - Explicit content flag

### Machine Learning Model
- **Algorithm**: K-Nearest Neighbors (KNN)
- **Features Used**: `popularity`, `duration_ms`
- **Neighbors**: 10 (configurable)
- **Distance Metric**: Euclidean distance
- **Training**: Automatic on app startup if pickled model fails to load

### Backend API Endpoints

#### `GET /api/songs`
Returns a list of available songs (limited to first 100)

**Response:**
```json
{
  "success": true,
  "songs": [
    {
      "name": "Song Name",
      "artists": "Artist Name",
      "genre": "pop"
    }
  ]
}
```

#### `POST /api/recommend`
Get song recommendations based on input

**Request:**
```json
{
  "song_name": "Acoustic",
  "num_recommendations": 5
}
```

**Response:**
```json
{
  "success": true,
  "input_song": "Acoustic",
  "recommendations": [
    {
      "song_name": "Similar Song",
      "artist": "Artist Name",
      "genre": "acoustic",
      "popularity": 58
    }
  ]
}
```

#### `GET /api/search?q=query`
Search for songs by name or artist

**Response:**
```json
{
  "success": true,
  "results": [
    {
      "song_name": "Matching Song",
      "artist": "Artist Name",
      "genre": "pop"
    }
  ]
}
```

---

## 💻 Technology Stack

| Component | Technology |
|-----------|-----------|
| **Backend** | Flask 2.3.3 (Python) |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **ML Framework** | scikit-learn 1.3.0 |
| **Data Processing** | pandas 2.0.3, numpy 1.24.3 |
| **Containerization** | Docker, Docker Compose |
| **Web Server** | Gunicorn (Docker), Flask Dev Server (Local) |

---

## 🔧 Configuration

### Change Port
Edit `docker-compose.yml`:
```yaml
ports:
  - "8080:5000"  # Use port 8080 instead of 5000
```

### Modify Features for KNN
Edit `app.py` to change which features are used:
```python
feature_columns = ['popularity', 'duration_ms', 'energy', 'danceability']
```

### Adjust Number of Neighbors
Edit `app.py`:
```python
model = NearestNeighbors(n_neighbors=15, metric='euclidean')  # Default is 10
```

---

## 🐛 Troubleshooting

### Port Already in Use
**Error**: `Port 5000 is already in use`

**Solution**: 
- Change the port in `docker-compose.yml` to use 8080 or another available port
- Or stop the process using port 5000

### Docker Build Timeout
**Error**: `Read timed out during pip install`

**Solution**: 
- Increase timeout in `Dockerfile`:
  ```dockerfile
  RUN pip install --no-cache-dir --timeout 600 -r requirements.txt
  ```
- Or use manual setup without Docker

### Model Loading Error
**Error**: `Can't get attribute 'KNNRecommender'`

**Solution**: 
- This is expected! The app automatically rebuilds the model from your dataset
- No action needed - the app handles this automatically

### CSV Not Found
**Error**: `No CSV file found`

**Solution**: 
- Ensure `spotify_tracks.csv` is in the same directory as `app.py`
- Check the filename is correct (case-sensitive on Linux)

---

## 🚀 Future Enhancements

- [ ] Integration with Spotify Web API for real-time data
- [ ] User authentication and personal playlists
- [ ] Audio preview playback
- [ ] Advanced filtering (by genre, popularity, year)
- [ ] Collaborative filtering recommendations
- [ ] Export recommendations to Spotify playlist
- [ ] More audio features (energy, danceability, valence)
- [ ] Recommendation explanations (why songs are similar)

---

## 📝 Development

### Add More Features to Model

1. Ensure your CSV has the feature columns
2. Update `app.py` to include them:
```python
feature_columns = [col for col in numeric_cols 
                  if col in ['popularity', 'duration_ms', 'energy', 'danceability', 'valence']]
```

### Retrain Model Manually

```python
from sklearn.neighbors import NearestNeighbors
import pandas as pd
import pickle

# Load dataset
df = pd.read_csv('spotify_tracks.csv')

# Prepare features
X = df[['popularity', 'duration_ms']].fillna(0).values

# Train model
model = NearestNeighbors(n_neighbors=10, metric='euclidean')
model.fit(X)

# Save model
with open('knn_recommender.pkl', 'wb') as f:
    pickle.dump(model, f)
```

---

## 📜 License

This project is open source and available under the MIT License.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

---

## 👨‍💻 Author

Created as a machine learning recommendation system project.

---

## 🙏 Acknowledgments

- Dataset: Spotify tracks with genre classification
- UI Design: Inspired by Spotify's modern interface
- Algorithm: K-Nearest Neighbors from scikit-learn

---

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Ensure Docker Desktop is running (if using Docker)
3. Verify all files are in the correct directory
4. Check terminal output for specific error messages

---

**🎵 Enjoy discovering new music with AI-powered recommendations! 🎵**
