function showToast(message, isError = false) {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = 'toast show' + (isError ? ' error' : '');
    setTimeout(() => {
        toast.className = 'toast';
    }, 2500);
}

function removeFromWishlist(productId, btn) {
    btn.disabled = true;
    btn.textContent = 'Removing...';

    fetch(`/api/products/${productId}`, {
        method: 'DELETE',
        headers: { 'Content-Type': 'application/json' }
    })
        .then(response => {
            if (!response.ok) {
                throw new Error('Server returned an error');
            }
            return response.json();
        })
        .then(data => {
            const card = document.getElementById(`product-${productId}`);
            card.remove(); // update the DOM without reloading the page

            showToast(data.message || 'Removed from wishlist!');

            // If the list is now empty, show a friendly empty state
            const list = document.getElementById('product-list');
            if (!list.children.length) {
                list.innerHTML = '<p class="empty-msg">Your wishlist is empty.</p>';
            }
        })
        .catch(error => {
            console.error('Error removing product:', error);
            showToast('Something went wrong. Please try again.', true);
            btn.disabled = false;
            btn.textContent = 'Remove from Wishlist';
        });
}
