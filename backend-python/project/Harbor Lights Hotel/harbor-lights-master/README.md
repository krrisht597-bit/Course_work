# Harbor Lights - Hotel Management Website

Frontend: existing HTML/CSS/JS template  |  Backend: Django + DRF + JWT  |  DB: MongoDB Atlas

## Run the backend
```
cd hotel_backend
python -m venv venv
venv\Scripts\activate            (Mac/Linux: source venv/bin/activate)
pip install -r ../requirements.txt
python manage.py migrate
python manage.py createsuperuser   # this account can use admin.html (is_staff)
python manage.py runserver
```
Optional (recommended): put secrets in environment variables instead of settings.py
`MONGODB_URI` and `DJANGO_SECRET_KEY`.

## Run the frontend
Do NOT open the html files by double-click. From the `harbor-lights-master` folder (the one with index.html):
```
python -m http.server 5500
```
Open http://127.0.0.1:5500/index.html
The backend address is set once in `js/api.js` (`API_BASE`).

## Images
`room.image` / `food.image` store only the file NAME from the `images/` folder, e.g. `room-1.jpg`, `menu-3.jpg`.

## Pages
index (book a room) | rooms | restaurant | cart (checkout) | checkout | order-confirmation | login | registration | admin

## API
| Method | URL | Who |
|---|---|---|
| POST | /api/register/ , /api/login/ , /api/token/refresh/ | public |
| GET | /api/rooms/ , /api/rooms/<id>/ , /api/foods/ , /api/foods/<id>/ | public |
| POST PUT DELETE | /api/rooms/ , /api/rooms/<id>/ , /api/foods/ , /api/foods/<id>/ | admin (is_staff) |
| GET POST | /api/bookings/ | logged in (own bookings; admin sees all) |
| GET PUT DELETE | /api/bookings/<id>/ | owner / admin |
| PUT | /api/bookings/<id>/cancel/ | owner / admin |
| GET POST | /api/orders/ | logged in (own orders; admin sees all) |
| GET | /api/orders/<id>/ | owner / admin |
| PUT DELETE | /api/orders/<id>/ | admin only |

## Postman
1. POST /api/register/  body `{"username":"sam","password":"secret1"}`
2. POST /api/login/ -> copy `access`. In Postman: Authorization -> Bearer Token.
3. GET /api/rooms/ (no token needed). Create rooms/foods with the admin account token.
4. POST /api/bookings/ `{"guest_name":"Sam","guest_email":"s@x.com","room":"<room id>","check_in":"2026-12-01","check_out":"2026-12-03","guests":2}`
   Send it again -> 400 "This room is already booked."
5. POST /api/orders/ `{"booking_id":"<booking id>","items":[{"id":"<food id>","quantity":2}]}`
   (price/total are ignored - the server calculates them)
6. Call the same URLs without a token -> 401. With another user's token -> 404.

## Tests
`python manage.py test myapp` (creates a test database on your MongoDB)
