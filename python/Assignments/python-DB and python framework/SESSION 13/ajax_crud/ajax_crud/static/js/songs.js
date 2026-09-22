function showToast(message, isError = false) {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = 'toast show' + (isError ? ' error' : '');
    setTimeout(() => {
        toast.className = 'toast';
    }, 2500);
}

function deleteSong(songId, btn) {
    btn.disabled = true;
    btn.textContent = 'Deleting...';

    fetch(`/api/songs/${songId}`, {
        method: 'DELETE',
        headers: { 'Content-Type': 'application/json' }
    })
        .then(response => {
            if (!response.ok) {
                throw new Error('Failed to delete song');
            }
            return response.json();
        })
        .then(data => {
            // Remove the song's row from the DOM only after a successful response
            const row = document.getElementById(`song-${songId}`);
            row.style.opacity = '0';
            row.style.transform = 'translateX(20px)';
            setTimeout(() => row.remove(), 200);

            showToast(data.message || 'Song deleted!');
        })
        .catch(error => {
            console.error('Delete failed:', error);
            showToast('Could not delete song. Try again.', true);
            btn.disabled = false;
            btn.textContent = 'Delete';
        });
}
