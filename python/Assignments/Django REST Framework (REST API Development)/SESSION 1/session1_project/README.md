# Session 4 Assignment — Authentication & Permissions

Django REST Framework project covering all 5 tasks from the assignment:

| # | Task | Endpoint | Auth type |
|---|------|----------|-----------|
| 1 | Music app playlists | `/api/playlists/` | BasicAuthentication |
| 2 | Zomato-style orders | `/api/orders/` | TokenAuthentication |
| 3 | Flipkart-style cart | `/api/cart/` | SessionAuthentication (+ IsAuthenticated, 403 for anon) |
| 4 | BookMyShow-style tickets | `/api/tickets/` | Custom `IsPremiumUser` permission |
| 5 | Token vs Session write-up | `auth_comparison.txt` (in project root) | — |

## Project structure

```
campus_apis/
├── manage.py
├── auth_comparison.txt          <- Task 5 answer
├── campus_apis/                 <- project settings/urls
│   ├── settings.py
│   └── urls.py
└── core/                        <- the app with everything
    ├── models.py                <- Playlist, Order, CartItem, Ticket, UserProfile(is_premium)
    ├── permissions.py           <- IsPremiumUser (Task 4)
    ├── serializers.py
    ├── views_playlists.py       <- Task 1
    ├── views_orders.py          <- Task 2
    ├── views_cart.py            <- Task 3
    ├── views_tickets.py         <- Task 4
    └── management/commands/seed_demo_data.py  <- creates test users
```

## Setup

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install django djangorestframework

python manage.py migrate
python manage.py seed_demo_data   # creates 2 demo users with tokens
python manage.py createsuperuser  # optional, for /admin/
python manage.py runserver
```

`seed_demo_data` creates:
- `alice` / `alicepass123` → regular (non-premium) user
- `bob_premium` / `bobpass123` → premium user (`is_premium=True`)

and prints an auth Token for each — copy these for testing Task 2/4.

You can also generate a token for any user manually:
```bash
python manage.py drf_create_token <username>
# or hit the API:
curl -X POST http://127.0.0.1:8000/api/auth/token/ -d "username=alice&password=alicepass123"
```

## Testing each task (curl examples)

### Task 1 — BasicAuthentication (`/api/playlists/`)
```bash
# No auth -> 401
curl -i http://127.0.0.1:8000/api/playlists/

# With Basic auth -> 200 / 201
curl -u alice:alicepass123 http://127.0.0.1:8000/api/playlists/
curl -u alice:alicepass123 -X POST http://127.0.0.1:8000/api/playlists/ \
  -d "name=Workout Mix" -d "description=Pump up songs"
```

### Task 2 — TokenAuthentication (`/api/orders/`)
```bash
TOKEN=<alice's token from seed_demo_data>

# No token -> 401
curl -i http://127.0.0.1:8000/api/orders/

# With token -> 200 / 201
curl -H "Authorization: Token $TOKEN" http://127.0.0.1:8000/api/orders/
curl -H "Authorization: Token $TOKEN" -X POST http://127.0.0.1:8000/api/orders/ \
  -d "restaurant_name=Domino's" -d "items=Pizza, Garlic Bread" -d "total_price=499.00"
```

### Task 3 — SessionAuthentication (`/api/cart/`)
```bash
# No session -> 403 Forbidden (not 401, as required by the task)
curl -i http://127.0.0.1:8000/api/cart/

# Log in through the browsable API in a real browser:
#   http://127.0.0.1:8000/api-auth/login/
# then visit http://127.0.0.1:8000/api/cart/ to GET/POST while logged in.
```

### Task 4 — Custom `IsPremiumUser` permission (`/api/tickets/`)
```bash
ALICE_TOKEN=<non-premium user's token>
BOB_TOKEN=<premium user's token>

# Non-premium -> 403 Forbidden
curl -H "Authorization: Token $ALICE_TOKEN" -X POST http://127.0.0.1:8000/api/tickets/ \
  -d "movie_name=Inception" -d "seat_number=A12" -d "show_time=7:30 PM" -d "price=350.00"

# Premium -> 201 Created
curl -H "Authorization: Token $BOB_TOKEN" -X POST http://127.0.0.1:8000/api/tickets/ \
  -d "movie_name=Inception" -d "seat_number=A12" -d "show_time=7:30 PM" -d "price=350.00"
```

### Task 5 — Token vs Session write-up
See `auth_comparison.txt` in the project root — a full interview-style
explanation of the difference between TokenAuthentication and
SessionAuthentication.

## Notes
- All endpoints have been manually tested end-to-end (see status codes above) — everything returns the expected 200/201/401/403 responses.
- `UserProfile.is_premium` is auto-created for every new `User` via a signal (`core/signals.py`), so you can flip it from Django admin (`/admin/`) too.
- No global `DEFAULT_AUTHENTICATION_CLASSES` is set in `settings.py` on purpose — each task's view explicitly sets its own `authentication_classes`, exactly like the assignment asks for.
