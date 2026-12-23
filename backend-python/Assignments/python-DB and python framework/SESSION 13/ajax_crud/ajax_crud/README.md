# Session 13 — CRUD using AJAX

Flask backend + vanilla JS `fetch()` frontend. Covers all 4 tasks.

## Run it

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000/

## Where each task lives

| Task | Page | Route | JS file | API endpoint |
|---|---|---|---|---|
| 1. Songs playlist delete | `/songs` | `songs_page` | `static/js/songs.js` | `DELETE /api/songs/<id>` |
| 2. Flipkart wishlist remove | `/products` | `products_page` | `static/js/products.js` | `DELETE /api/products/<id>` |
| 3. BookMyShow Watch Later + success message | `/watchlist` | `watchlist_page` | `static/js/watchlist.js` | `DELETE /api/watchlist/<id>` |
| 4. Debug: broken vs fixed DOM update | `/debug` | `debug_page` | `static/js/debug_broken.js` + `static/js/debug_fixed.js` | `DELETE /api/playlists/<id>` |

## Notes

- Data is stored in plain Python lists in `app.py` (in-memory / "dummy" backend), so it resets
  every time you restart the server — that's expected and matches the "dummy endpoint" spirit
  of Task 1.
- Task 4's bug: the broken JS logs the server's success response but never calls
  `.remove()` (or similar) on the matching DOM element, so the deleted item stays visible.
  The fix grabs the element by id inside `.then()` and removes it after confirming
  `response.ok`.
