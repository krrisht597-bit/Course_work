# Restaurant CRUD API (Django REST Framework)

Session 2 assignment — Serializers + CRUD API Development.

## What's included

| Task | Where |
|---|---|
| 1. `Restaurant` model (name, cuisine, rating) + admin registration | `restaurants/models.py`, `restaurants/admin.py` |
| 2. `RestaurantSerializer` (ModelSerializer) | `restaurants/serializers.py` |
| 3. CRUD API using `APIView` (POST, GET list, PUT/PATCH, DELETE) | `restaurants/views.py` |
| 4. Proper HTTP status codes (201, 200, 404, 400) | `restaurants/views.py` |
| 5. Refactor using `GenericAPIView` + mixins | `restaurants/views_generic.py` |

Two parallel sets of endpoints are provided so you can compare the
"plain APIView" approach (task 3/4) against the "GenericAPIView + mixins"
approach (task 5), which needs far less boilerplate code.

## Setup

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser   # to log into /admin/

python manage.py runserver
```

## Endpoints

### Task 3 & 4 — plain `APIView`

| Method | URL | Description | Success | Errors |
|---|---|---|---|---|
| GET | `/api/restaurants/` | List all restaurants | 200 | – |
| POST | `/api/restaurants/` | Create a restaurant | 201 | 400 |
| GET | `/api/restaurants/<id>/` | Retrieve one restaurant | 200 | 404 |
| PUT | `/api/restaurants/<id>/` | Full update by id | 200 | 400 / 404 |
| PATCH | `/api/restaurants/<id>/` | Partial update by id | 200 | 400 / 404 |
| DELETE | `/api/restaurants/<id>/` | Delete by id | 200 | 404 |

### Task 5 — `GenericAPIView` + mixins

| Method | URL | Description |
|---|---|---|
| GET | `/api/generic/restaurants/` | List all restaurants |
| POST | `/api/generic/restaurants/` | Create a restaurant |
| GET | `/api/generic/restaurants/<id>/` | Retrieve one restaurant |
| PUT | `/api/generic/restaurants/<id>/` | Full update by id |
| PATCH | `/api/generic/restaurants/<id>/` | Partial update by id |
| DELETE | `/api/generic/restaurants/<id>/` | Delete by id (204 No Content) |

## Example request

```bash
curl -X POST http://127.0.0.1:8000/api/restaurants/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Pizza Palace", "cuisine": "Italian", "rating": 4.5}'
```

## Admin panel

Visit `http://127.0.0.1:8000/admin/` and log in with the superuser you
created to add/edit/delete restaurants through Django's built-in admin UI.

All endpoints were smoke-tested locally (create, list, partial update,
not-found, bad-request, and delete) and returned the expected status
codes before this project was packaged.
