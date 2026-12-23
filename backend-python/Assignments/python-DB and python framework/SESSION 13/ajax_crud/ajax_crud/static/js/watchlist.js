function removeFromWatchLater(movieId, btn) {
    btn.disabled = true;
    btn.textContent = 'Removing...';

    // Sending a JSON request via fetch's DELETE method
    fetch(`/api/watchlist/${movieId}`, {
        method: 'DELETE',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ movieId })
    })
        .then(response => {
            if (!response.ok) {
                throw new Error('Failed to remove movie');
            }
            return response.json();
        })
        .then(data => {
            // Remove the card from the DOM
            const card = document.getElementById(`movie-${movieId}`);
            card.remove();

            // Show a dynamic success message built from the server's response
            const successBox = document.getElementById('success-message');
            successBox.textContent = `✅ ${data.message}`;
            successBox.style.display = 'block';

            // Hide it again after a few seconds
            clearTimeout(window._watchlistTimer);
            window._watchlistTimer = setTimeout(() => {
                successBox.style.display = 'none';
            }, 3000);

            const list = document.getElementById('movie-list');
            if (!list.children.length) {
                list.innerHTML = '<p class="empty-msg">No movies in your Watch Later list.</p>';
            }
        })
        .catch(error => {
            console.error('Error removing movie:', error);
            btn.disabled = false;
            btn.textContent = 'Remove';
        });
}
