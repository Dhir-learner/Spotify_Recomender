from flask import Flask, render_template, request, jsonify
import pickle
import pandas as pd
import numpy as np
from flask_cors import CORS
import os
import glob

app = Flask(__name__)
CORS(app)

# Load the KNN model
from sklearn.neighbors import NearestNeighbors

model = None
dataset = None
feature_columns = []

# Try to load the pickled model (may fail due to version issues)
try:
    with open('knn_recommender.pkl', 'rb') as f:
        model = pickle.load(f)
    print("✓ Pre-trained model loaded successfully!")
except Exception as e:
    print(f"Could not load pickled model: {e}")
    print("Will build a fresh model from dataset...")

# Try to load dataset from CSV files in the directory
csv_files = glob.glob('*.csv')
if csv_files:
    try:
        dataset_file = csv_files[0]  # Use the first CSV file found
        dataset = pd.read_csv(dataset_file)
        print(f"Dataset loaded from {dataset_file}")
        print(f"Dataset shape: {dataset.shape}")
        print(f"Columns: {dataset.columns.tolist()}")
        
        # Identify likely feature columns (numeric columns excluding ID-like columns)
        numeric_cols = dataset.select_dtypes(include=[np.number]).columns.tolist()
        # Exclude columns that look like IDs or indices
        feature_columns = [col for col in numeric_cols 
                          if not any(x in col.lower() for x in ['id', 'index', 'unnamed'])]
        print(f"Using feature columns: {feature_columns}")
        
    except Exception as e:
        print(f"Error loading dataset: {e}")

# If no CSV found, create a minimal placeholder
if dataset is None:
    print("WARNING: No dataset CSV file found in directory!")
    print("Please add your Spotify dataset CSV file to this folder.")
    dataset = pd.DataFrame({
        'song_name': ['Please add your dataset CSV file'],
        'artist': ['No data available'],
        'genre': ['Unknown']
    })
else:
    # If model failed to load, build a fresh one from the dataset
    if model is None and len(feature_columns) > 0:
        print("Building fresh KNN model from dataset...")
        try:
            X = dataset[feature_columns].fillna(0).values  # Fill NaN with 0
            model = NearestNeighbors(n_neighbors=min(10, len(dataset)-1), metric='euclidean')
            model.fit(X)
            print(f"✓ Fresh KNN model trained with {len(feature_columns)} features!")
        except Exception as e:
            print(f"Error building model: {e}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/songs', methods=['GET'])
def get_songs():
    """Get list of available songs"""
    try:
        if dataset is None:
            return jsonify({'success': False, 'error': 'Dataset not loaded. Please add your CSV file.'}), 500
        
        # Get available columns
        available_cols = []
        for col in ['song_name', 'artist', 'genre', 'track_name', 'artists']:
            if col in dataset.columns:
                available_cols.append(col)
        
        if not available_cols:
            available_cols = dataset.columns.tolist()[:3]  # Take first 3 columns
            
        songs_list = dataset[available_cols].head(100).to_dict('records')
        return jsonify({'success': True, 'songs': songs_list})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/recommend', methods=['POST'])
def recommend():
    """Get song recommendations based on input"""
    try:
        if dataset is None or model is None:
            return jsonify({'success': False, 'error': 'Dataset or model not loaded. Please add your CSV file.'}), 500
            
        data = request.json
        song_name = data.get('song_name', '')
        num_recommendations = data.get('num_recommendations', 5)
        
        if not song_name:
            return jsonify({'success': False, 'error': 'Song name is required'}), 400
        
        # Detect song name column
        song_col = None
        for col in ['song_name', 'track_name', 'name', 'title']:
            if col in dataset.columns:
                song_col = col
                break
        
        if song_col is None:
            song_col = dataset.columns[0]  # Use first column as fallback
        
        # Find the song in dataset
        song_idx = dataset[dataset[song_col].str.lower() == song_name.lower()].index
        
        if len(song_idx) == 0:
            return jsonify({'success': False, 'error': 'Song not found in database'}), 404
        
        # Get recommendations using KNN model
        if len(feature_columns) > 0:
            # Use the detected feature columns
            features = dataset[feature_columns].values
            
            # Get nearest neighbors
            distances, indices = model.kneighbors(
                features[song_idx[0]].reshape(1, -1),
                n_neighbors=min(num_recommendations + 1, len(dataset))
            )
            
            # Exclude the input song itself
            recommended_indices = indices[0][1:]
            recommended_songs = dataset.iloc[recommended_indices]
            
            # Detect column names
            artist_col = None
            for col in ['artist', 'artists', 'artist_name']:
                if col in dataset.columns:
                    artist_col = col
                    break
            
            genre_col = None
            for col in ['genre', 'genres', 'track_genre']:
                if col in dataset.columns:
                    genre_col = col
                    break
            
            popularity_col = None
            for col in ['popularity', 'pop', 'views', 'streams']:
                if col in dataset.columns:
                    popularity_col = col
                    break
            
            recommendations = []
            for idx, row in recommended_songs.iterrows():
                rec = {
                    'song_name': str(row[song_col])
                }
                if artist_col:
                    rec['artist'] = str(row[artist_col])
                else:
                    rec['artist'] = 'Unknown'
                    
                if genre_col:
                    rec['genre'] = str(row[genre_col])
                else:
                    rec['genre'] = 'Unknown'
                    
                if popularity_col:
                    rec['popularity'] = int(row[popularity_col]) if pd.notna(row[popularity_col]) else 50
                else:
                    rec['popularity'] = 50
                    
                recommendations.append(rec)
            
            return jsonify({
                'success': True,
                'input_song': song_name,
                'recommendations': recommendations
            })
        else:
            return jsonify({'success': False, 'error': 'No feature columns detected'}), 500
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/search', methods=['GET'])
def search_songs():
    """Search for songs by name or artist"""
    try:
        if dataset is None:
            return jsonify({'success': False, 'error': 'Dataset not loaded'}), 500
            
        query = request.args.get('q', '').lower()
        if not query:
            return jsonify({'success': True, 'results': []})
        
        # Detect column names
        song_col = None
        for col in ['song_name', 'track_name', 'name', 'title']:
            if col in dataset.columns:
                song_col = col
                break
        
        if song_col is None:
            song_col = dataset.columns[0]
            
        artist_col = None
        for col in ['artist', 'artists', 'artist_name']:
            if col in dataset.columns:
                artist_col = col
                break
        
        genre_col = None
        for col in ['genre', 'genres', 'track_genre']:
            if col in dataset.columns:
                genre_col = col
                break
        
        # Search in song names and artists
        mask = dataset[song_col].str.lower().str.contains(query, na=False)
        if artist_col:
            mask = mask | dataset[artist_col].str.lower().str.contains(query, na=False)
        
        results = dataset[mask].head(20)  # Limit to 20 results
        
        search_results = []
        for idx, row in results.iterrows():
            result = {'song_name': str(row[song_col])}
            if artist_col:
                result['artist'] = str(row[artist_col])
            else:
                result['artist'] = 'Unknown'
            if genre_col:
                result['genre'] = str(row[genre_col])
            else:
                result['genre'] = 'Unknown'
            search_results.append(result)
        
        return jsonify({'success': True, 'results': search_results})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
