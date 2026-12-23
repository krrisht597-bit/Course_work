# Session 6 - Django Forms Basics (Full Runnable Project)

This is a **complete, ready-to-run Django project** — no extra setup needed
beyond installing Django and running the server.

## Folder structure
```
session6_django_full_project/
├── manage.py
├── myproject/          <- Django settings folder (already configured)
│   ├── settings.py      (restaurant_app already added to INSTALLED_APPS)
│   ├── urls.py          (restaurant_app.urls already included)
│   ├── wsgi.py
│   └── asgi.py
└── restaurant_app/     <- The app with all 4 tasks implemented
    ├── forms.py
    ├── views.py
    ├── urls.py
    └── templates/restaurant_app/
        ├── add_restaurant.html
        └── success.html
```

## How to run

1. Install Django (if not already installed):
   ```
   pip install django
   ```

2. Open a terminal in this folder (the one containing `manage.py`) and run:
   ```
   python manage.py migrate
   python manage.py runserver
   ```

3. Open your browser at:
   ```
   http://127.0.0.1:8000/add-restaurant/
   ```

That's it — no need to run `django-admin startproject` or manually edit
`settings.py`/`urls.py`, everything is already wired up.

## Tasks implemented

**Task 1 — GET rendering**
`AddRestaurantForm` (in `restaurant_app/forms.py`) has: restaurant name,
cuisine type, contact email. Visiting the URL with GET shows the empty form.

**Task 2 — POST handling**
Submitting the form sends a POST request. On success, `success.html` shows
the submitted data.

**Task 3 — Validation**
- `restaurant_name` — minimum 3 characters (`MinLengthValidator`)
- `contact_email` — must be a valid email (Django's `EmailField`)
- Errors show above the fields via `{{ form.errors }}` and per-field via
  `{{ form.field.errors }}`.

**Task 4 — CSRF protection**
`{% csrf_token %}` is inside the `<form>` tag in `add_restaurant.html`.
Submitting without it returns **403 Forbidden** (tested and verified).

Test with curl (should return 403 Forbidden):
```
curl -X POST http://127.0.0.1:8000/add-restaurant/ \
  -d "restaurant_name=Test&cuisine_type=Italian&contact_email=test@example.com"
```
