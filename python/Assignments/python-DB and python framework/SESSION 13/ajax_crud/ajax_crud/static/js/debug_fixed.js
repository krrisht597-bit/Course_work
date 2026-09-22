// ✅ FIXED VERSION
// Same fetch() DELETE call, but the .then() now:
//   1. checks response.ok before treating it as success
//   2. grabs the specific DOM element by id
//   3. calls .remove() on it so the UI actually updates

function showToast(message, isError = false) {
    const toast = document.getElementById('toast');
    if (!toast) return;
    toast.textContent = message;
    toast.className = 'toast show' + (isError ? ' error' : '');
    setTimeout(() => { toast.className = 'toast'; }, 2500);
}

function deletePlaylistFixed(playlistId, btn) {
    btn.disabled = true;

    fetch(`/api/playlists/${playlistId}`, {
        method: 'DELETE'
    })
        .then(response => {
            if (!response.ok) {
                throw new Error('Failed to delete playlist');
            }
            return response.json();
        })
        .then(data => {
            // FIX: actually remove the element from the DOM
            const el = document.getElementById(`fixed-${playlistId}`);
            if (el) el.remove();

            showToast(data.message || 'Playlist deleted');
        })
        .catch(error => {
            console.error('Error:', error);
            btn.disabled = false;
        });
}
