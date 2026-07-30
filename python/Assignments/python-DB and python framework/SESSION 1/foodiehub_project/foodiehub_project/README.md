# foodiehub_project — Session 1 Notes

## Task 3: Purpose of each key file

- **manage.py** — Command-line utility to interact with the project (run server, make migrations, create superuser, etc.). You'll use this constantly during development.
- **settings.py** — The project's central configuration file: database settings, installed apps, middleware, templates, static files, timezone, secret key, etc.
- **urls.py** — The URL routing table (URLconf). Maps incoming URL paths to the views that should handle them.
- **wsgi.py** — Entry point for WSGI-compatible web servers (like Gunicorn) to serve the project synchronously in production.
- **asgi.py** — Entry point for ASGI-compatible servers (like Daphne/Uvicorn) to serve the project asynchronously — needed for WebSockets, async views, etc.

## Task 4: Django vs Flask (3-4 lines)

Django is a "batteries-included" framework — ORM, admin panel, auth, and forms come built-in, making it faster to build a full app like a food delivery platform (e.g. Zomato) without picking extra libraries. Flask is a micro-framework — lightweight and flexible, but you must add your own ORM, auth, etc. For an app like Zomato with users, orders, restaurants, and an admin dashboard, Django is the better fit since its built-in admin and ORM save huge development time. Flask would suit a smaller app or a simple API/microservice where you want full control with minimal overhead.

## How to run this project

```bash
pip install django
cd foodiehub_project
python manage.py runserver
```

Then open http://127.0.0.1:8000/ in your browser.
