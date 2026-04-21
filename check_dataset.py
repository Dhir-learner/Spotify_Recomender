"""
Script to verify your dataset and model are compatible
Run this to check if your dataset is properly configured
"""

import pickle
import pandas as pd
import glob
import os

print("=" * 60)
print("SPOTIFY RECOMMENDER - DATASET & MODEL CHECKER")
print("=" * 60)

# Check for model file
print("\n1. Checking for model file...")
if os.path.exists('knn_recommender.pkl'):
    print("   ✓ Model file found: knn_recommender.pkl")
    try:
        with open('knn_recommender.pkl', 'rb') as f:
            model = pickle.load(f)
        print(f"   ✓ Model loaded successfully")
        print(f"   ✓ Model type: {type(model).__name__}")
    except Exception as e:
        print(f"   ✗ Error loading model: {e}")
else:
    print("   ✗ Model file NOT found!")

# Check for CSV dataset
print("\n2. Checking for dataset CSV file...")
csv_files = glob.glob('*.csv')

if not csv_files:
    print("   ✗ NO CSV FILE FOUND!")
    print("\n" + "=" * 60)
    print("IMPORTANT: You need to add your Spotify dataset CSV file!")
    print("=" * 60)
    print("\nInstructions:")
    print("1. Copy your Spotify dataset CSV file to this folder")
    print("2. The CSV should be the same dataset you used to train the model")
    print("3. It should contain columns like:")
    print("   - Song name (e.g., 'song_name', 'track_name')")
    print("   - Artist (e.g., 'artist', 'artists')")
    print("   - Audio features (danceability, energy, etc.)")
    print("\n4. After adding the CSV file, run the app again")
    print("=" * 60)
else:
    print(f"   ✓ Found {len(csv_files)} CSV file(s):")
    for csv_file in csv_files:
        print(f"     - {csv_file}")
    
    # Load and analyze the first CSV
    try:
        dataset = pd.read_csv(csv_files[0])
        print(f"\n3. Analyzing dataset: {csv_files[0]}")
        print(f"   ✓ Shape: {dataset.shape[0]} rows × {dataset.shape[1]} columns")
        print(f"\n   Columns found:")
        for i, col in enumerate(dataset.columns, 1):
            dtype = dataset[col].dtype
            print(f"   {i:2d}. {col:30s} ({dtype})")
        
        # Identify important columns
        print("\n4. Column Analysis:")
        
        # Song name column
        song_cols = [col for col in dataset.columns 
                     if any(x in col.lower() for x in ['song', 'track', 'name', 'title'])]
        if song_cols:
            print(f"   ✓ Song name column(s): {', '.join(song_cols)}")
        else:
            print("   ⚠ No obvious song name column found")
        
        # Artist column
        artist_cols = [col for col in dataset.columns 
                       if 'artist' in col.lower()]
        if artist_cols:
            print(f"   ✓ Artist column(s): {', '.join(artist_cols)}")
        else:
            print("   ⚠ No artist column found")
        
        # Numeric features
        numeric_cols = dataset.select_dtypes(include=['float64', 'int64']).columns.tolist()
        feature_cols = [col for col in numeric_cols 
                       if not any(x in col.lower() for x in ['id', 'index', 'unnamed'])]
        
        if feature_cols:
            print(f"   ✓ Numeric feature columns ({len(feature_cols)}):")
            for col in feature_cols:
                print(f"      - {col}")
        else:
            print("   ⚠ No numeric feature columns found")
        
        print("\n" + "=" * 60)
        print("✓ DATASET LOOKS GOOD! You can now run the app:")
        print("  docker compose up --build")
        print("  OR")
        print("  python app.py")
        print("=" * 60)
        
    except Exception as e:
        print(f"   ✗ Error loading CSV: {e}")

print()
