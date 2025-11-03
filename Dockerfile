# Use Python 3.11 slim image for better compatibility
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies with longer timeout
RUN pip install --no-cache-dir --timeout 300 -r requirements.txt

# Copy application files (includes spotify_tracks.csv and knn_recommender.pkl)
COPY app.py .
COPY spotify_tracks.csv .
COPY knn_recommender.pkl .
COPY templates/ templates/
COPY static/ static/

# Expose port
EXPOSE 5000

# Set environment variables
ENV FLASK_APP=app.py
ENV PYTHONUNBUFFERED=1

# Run the application with Flask development server (simpler for this use case)
CMD ["python", "app.py"]
