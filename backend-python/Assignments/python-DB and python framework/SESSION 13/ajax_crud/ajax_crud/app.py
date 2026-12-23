from flask import Flask, render_template, jsonify

app = Flask(__name__)

# ---------------------------------------------------------------
# In-memory "dummy" data stores (reset every time the server restarts)
# ---------------------------------------------------------------

songs = [
    {"id": 1, "title": "Blinding Lights", "artist": "The Weeknd"},
    {"id": 2, "title": "Kesariya", "artist": "Arijit Singh"},
    {"id": 3, "title": "Shape of You", "artist": "Ed Sheeran"},
    {"id": 4, "title": "Apna Bana Le", "artist": "Arijit Singh"},
    {"id": 5, "title": "Levitating", "artist": "Dua Lipa"},
]

products = [
    {"id": 1, "name": "Samsung Galaxy M14", "price": 12999, "image": "📱"},
    {"id": 2, "name": "boAt Airdopes 141", "price": 1299, "image": "🎧"},
    {"id": 3, "name": "Noise ColorFit Pro 4", "price": 1999, "image": "⌚"},
    {"id": 4, "name": "HP 15s Laptop", "price": 42990, "image": "💻"},
]

watch_later = [
    {"id": 1, "title": "Pathaan", "genre": "Action"},
    {"id": 2, "title": "Jawan", "genre": "Thriller"},
    {"id": 3, "title": "12th Fail", "genre": "Drama"},
    {"id": 4, "title": "Animal", "genre": "Action"},
]

# Separate copy used only by the Task 4 debug demo, so it doesn't
# get exhausted by testing the other pages.
playlists = [
    {"id": 1, "name": "Workout Mix"},
    {"id": 2, "name": "Late Night Lofi"},
    {"id": 3, "name": "Road Trip Anthems"},
    {"id": 4, "name": "Bollywood Party"},
]


# ---------------------------------------------------------------
# Page routes
# ---------------------------------------------------------------

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/songs')
def songs_page():
    return render_template('songs.html', songs=songs)


@app.route('/products')
def products_page():
    return render_template('products.html', products=products)


@app.route('/watchlist')
def watchlist_page():
    return render_template('watchlist.html', movies=watch_later)


@app.route('/debug')
def debug_page():
    return render_template('debug.html', playlists=playlists)


# ---------------------------------------------------------------
# Task 1: dummy DELETE endpoint for songs
# ---------------------------------------------------------------
@app.route('/api/songs/<int:song_id>', methods=['DELETE'])
def delete_song(song_id):
    global songs
    songs = [s for s in songs if s['id'] != song_id]
    return jsonify({"success": True, "message": "Song removed from playlist"}), 200


# ---------------------------------------------------------------
# Task 2: DELETE endpoint for products (Remove from Wishlist)
# ---------------------------------------------------------------
@app.route('/api/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    global products
    products = [p for p in products if p['id'] != product_id]
    return jsonify({"success": True, "message": "Product removed from wishlist"}), 200


# ---------------------------------------------------------------
# Task 3: DELETE endpoint for "Watch Later" movies
# ---------------------------------------------------------------
@app.route('/api/watchlist/<int:movie_id>', methods=['DELETE'])
def delete_watchlist_movie(movie_id):
    global watch_later
    watch_later = [m for m in watch_later if m['id'] != movie_id]
    return jsonify({"success": True, "message": "Movie removed from your Watch Later list"}), 200


# ---------------------------------------------------------------
# Task 4: DELETE endpoint used by the debug demo (backend is fine,
# the bug we're fixing is purely on the frontend/DOM side)
# ---------------------------------------------------------------
@app.route('/api/playlists/<int:playlist_id>', methods=['DELETE'])
def delete_playlist(playlist_id):
    global playlists
    playlists = [p for p in playlists if p['id'] != playlist_id]
    return jsonify({"success": True, "message": "Playlist deleted"}), 200


if __name__ == '__main__':
    app.run(debug=True)
