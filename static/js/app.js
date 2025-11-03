// DOM Elements
const searchInput = document.getElementById('searchInput');
const searchResults = document.getElementById('searchResults');
const recommendBtn = document.getElementById('recommendBtn');
const numRecommendations = document.getElementById('numRecommendations');
const selectedSongSection = document.getElementById('selectedSongSection');
const selectedSongDiv = document.getElementById('selectedSong');
const loadingIndicator = document.getElementById('loadingIndicator');
const errorMessage = document.getElementById('errorMessage');
const recommendationsSection = document.getElementById('recommendationsSection');
const recommendationsDiv = document.getElementById('recommendations');

let selectedSong = null;
let allSongs = [];
let searchTimeout = null;

// Initialize the app
async function init() {
    try {
        const response = await fetch('/api/songs');
        const data = await response.json();
        
        if (data.success) {
            allSongs = data.songs;
        }
    } catch (error) {
        console.error('Error loading songs:', error);
    }
}

// Search functionality
searchInput.addEventListener('input', (e) => {
    const query = e.target.value.trim();
    
    // Clear previous timeout
    if (searchTimeout) {
        clearTimeout(searchTimeout);
    }
    
    if (query.length < 2) {
        searchResults.classList.remove('active');
        return;
    }
    
    // Debounce search
    searchTimeout = setTimeout(() => {
        performSearch(query);
    }, 300);
});

async function performSearch(query) {
    try {
        const response = await fetch(`/api/search?q=${encodeURIComponent(query)}`);
        const data = await response.json();
        
        if (data.success) {
            displaySearchResults(data.results);
        }
    } catch (error) {
        console.error('Search error:', error);
    }
}

function displaySearchResults(results) {
    if (results.length === 0) {
        searchResults.innerHTML = '<div class="search-result-item">No songs found</div>';
        searchResults.classList.add('active');
        return;
    }
    
    searchResults.innerHTML = results.map(song => `
        <div class="search-result-item" onclick="selectSong('${song.song_name}', '${song.artist}', '${song.genre}')">
            <div class="result-song-name">${song.song_name}</div>
            <div class="result-artist">${song.artist} • ${song.genre}</div>
        </div>
    `).join('');
    
    searchResults.classList.add('active');
}

function selectSong(songName, artist, genre) {
    selectedSong = { song_name: songName, artist: artist, genre: genre };
    
    searchInput.value = songName;
    searchResults.classList.remove('active');
    
    selectedSongDiv.innerHTML = `
        <div class="selected-song-name">${songName}</div>
        <div class="selected-song-artist">${artist} • ${genre}</div>
    `;
    
    selectedSongSection.style.display = 'block';
    recommendationsSection.style.display = 'none';
    errorMessage.style.display = 'none';
}

// Close search results when clicking outside
document.addEventListener('click', (e) => {
    if (!searchInput.contains(e.target) && !searchResults.contains(e.target)) {
        searchResults.classList.remove('active');
    }
});

// Get recommendations
recommendBtn.addEventListener('click', async () => {
    if (!selectedSong) {
        showError('Please select a song first');
        return;
    }
    
    const numRecs = parseInt(numRecommendations.value);
    
    // Show loading
    loadingIndicator.style.display = 'block';
    errorMessage.style.display = 'none';
    recommendationsSection.style.display = 'none';
    recommendBtn.disabled = true;
    
    try {
        const response = await fetch('/api/recommend', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                song_name: selectedSong.song_name,
                num_recommendations: numRecs
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayRecommendations(data.recommendations);
        } else {
            showError(data.error || 'Failed to get recommendations');
        }
    } catch (error) {
        showError('An error occurred while fetching recommendations');
        console.error('Recommendation error:', error);
    } finally {
        loadingIndicator.style.display = 'none';
        recommendBtn.disabled = false;
    }
});

function displayRecommendations(recommendations) {
    if (recommendations.length === 0) {
        showError('No recommendations found');
        return;
    }
    
    recommendationsDiv.innerHTML = recommendations.map((song, index) => `
        <div class="recommendation-card">
            <div class="card-number">${index + 1}</div>
            <div class="card-song-name">${song.song_name}</div>
            <div class="card-artist">${song.artist}</div>
            <div class="card-details">
                <span class="card-tag genre">${song.genre}</span>
                <span class="card-tag">Popularity: ${song.popularity}</span>
            </div>
        </div>
    `).join('');
    
    recommendationsSection.style.display = 'block';
    
    // Smooth scroll to recommendations
    recommendationsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
    recommendationsSection.style.display = 'none';
    
    setTimeout(() => {
        errorMessage.style.display = 'none';
    }, 5000);
}

// Initialize the app when DOM is loaded
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}
