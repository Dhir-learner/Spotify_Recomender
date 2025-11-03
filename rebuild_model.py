"""
Rebuild the KNN model from the dataset
Run this to create a fresh model that works with your current environment
"""
import pandas as pd
import pickle
from sklearn.neighbors import NearestNeighbors

print("Loading dataset...")
dataset = pd.read_csv('spotify_tracks.csv')
print(f"Dataset shape: {dataset.shape}")

# Use numeric columns as features
numeric_cols = dataset.select_dtypes(include=['float64', 'int64']).columns.tolist()
feature_cols = [col for col in numeric_cols if col not in ['id']]

print(f"Using features: {feature_cols}")

# Prepare features
X = dataset[feature_cols].values

# Create and train KNN model
print("Training KNN model...")
model = NearestNeighbors(n_neighbors=10, metric='euclidean')
model.fit(X)

# Save the model
print("Saving model...")
with open('knn_recommender_new.pkl', 'wb') as f:
    pickle.dump(model, f)

print("✓ New model saved as 'knn_recommender_new.pkl'")
print("\nYou can now:")
print("1. Delete or backup your old 'knn_recommender.pkl'")
print("2. Rename 'knn_recommender_new.pkl' to 'knn_recommender.pkl'")
print("3. Or update app.py to use 'knn_recommender_new.pkl'")
