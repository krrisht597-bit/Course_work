// ❌ BROKEN VERSION
// The fetch call correctly sends the DELETE request and the server
// correctly deletes the playlist. But the .then() only logs the
// response — it never removes the corresponding element from the DOM.
// Result: the deleted playlist keeps showing on the page until refresh.

function deletePlaylistBroken(playlistId, btn) {
    fetch(`/api/playlists/${playlistId}`, {
        method: 'DELETE'
    })
        .then(response => response.json())
        .then(data => {
            // BUG: success is logged, but the DOM element is never touched
            console.log('Server says:', data.message);
            btn.textContent = 'Deleted (but still here 👀)';
            btn.disabled = true;
        })
        .catch(error => console.error('Error:', error));
}
