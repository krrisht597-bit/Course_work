# Session 3 Assignment — ViewSets, Routers & Pagination

Django REST Framework project implementing a `Restaurant` API using
`ModelViewSet`, `DefaultRouter`, pagination, ordering, and filtering.

## Setup

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser   # optional, for /admin/

# Seed sample data (multiple cuisine types, for filter testing)
python manage.py shell < seed_data.py

python manage.py runserver
```

API root: http://127.0.0.1:8000/api/restaurants/

## Tasks & how to test each one

### Task 1 — ModelViewSet + DefaultRouter
`restaurants/views.py` defines `RestaurantViewSet(viewsets.ModelViewSet)`.
`config/urls.py` registers it on a `DefaultRouter`, auto-generating:
- `GET/POST /api/restaurants/`
- `GET/PUT/PATCH/DELETE /api/restaurants/{id}/`

### Task 2 — PageNumberPagination (3 per page)
Two ways to enable it (either works — pick one):

1. In `restaurants/views.py`, uncomment `RestaurantPageNumberPagination`
   and set `pagination_class = RestaurantPageNumberPagination`.
2. Or in `config/settings.py`, uncomment the `DEFAULT_PAGINATION_CLASS`
   and `PAGE_SIZE` lines in `REST_FRAMEWORK`.

Test:
```
GET /api/restaurants/?page=2
```

### Task 3 — LimitOffsetPagination (active by default in this project)
`pagination_class = LimitOffsetPagination` is set on `RestaurantViewSet`.

Test:
```
GET /api/restaurants/?limit=2&offset=2
```

### Task 4 — Ordering
`OrderingFilter` + `ordering_fields = ['name', 'cuisine']`.

Test:
```
GET /api/restaurants/?ordering=name
GET /api/restaurants/?ordering=-cuisine
```

### Task 5 — Filtering
`DjangoFilterBackend` + `filterset_fields = ['cuisine']`.

Test (after seeding data, which includes Italian and Chinese entries):
```
GET /api/restaurants/?cuisine=Italian
GET /api/restaurants/?cuisine=Chinese
```

## Project structure

```
restaurant_project/
├── config/                # project settings, urls
│   ├── settings.py
│   └── urls.py
├── restaurants/            # app
│   ├── models.py           # Restaurant model
│   ├── serializers.py      # RestaurantSerializer
│   ├── views.py            # RestaurantViewSet (Tasks 1-5)
│   └── admin.py
├── seed_data.py             # sample data loader
├── requirements.txt
└── manage.py
```
