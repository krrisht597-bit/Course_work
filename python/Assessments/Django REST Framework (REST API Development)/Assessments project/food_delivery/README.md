# Food Delivery REST API Backend — M5-A1 (Django REST Framework)

TOPS Technologies · Python M5 Assessment · Sections A, B, C, D all completed.

## Setup

```bash
cd food_delivery
pip install django djangorestframework
python manage.py makemigrations api
python manage.py migrate
python manage.py createsuperuser      # optional, for /admin/
python manage.py runserver
```

Create a test user + auth token (needed for the token-protected endpoints):

```bash
python manage.py shell -c "
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
u, _ = User.objects.get_or_create(username='testuser')
u.set_password('test12345'); u.save()
token, _ = Token.objects.get_or_create(user=u)
print(token.key)
"
```

Or hit `POST /api/token-auth/` with `username` and `password` to get a token
for any user (uses DRF's built-in `obtain_auth_token` view).

Send the token on protected endpoints as:
`Authorization: Token <your-token-here>`

## Project layout

- `api/models.py` — `Category`, `MenuItem`, `Order` (Order has an `owner` FK to `User`)
- `api/serializers.py` — `CategorySerializer`, `MenuItemSerializer` (validates
  `price > 0`, non-empty name), `OrderSerializer` (validates `quantity >= 1`,
  non-empty `customer_name`) — all `ModelSerializer`
- `api/permissions.py` — `IsOwner`, a custom object-level permission (Scenario 5)
- `api/views.py` — all Task 1–4 views + Section C capstone ViewSets
- `api/urls.py` — Task-specific routes + `DefaultRouter` routes
- `SECTION_A_CONCEPT_ANSWERS.md` — written answers to the 6 concept scenarios
- `section_d_ai_learning/` — AI prompt, AI's original (buggy) code, corrected
  code, and notes for Section D

## API Endpoints

### Task 1 — Category listing (read-only, ListAPIView)
| Method | URL | Description |
|---|---|---|
| GET | `/api/categories/` | List all categories → 200 |

### Task 2 — MenuItem CRUD (APIView, price validation)
| Method | URL | Description |
|---|---|---|
| GET | `/api/menu-items/` | List all menu items → 200 |
| POST | `/api/menu-items/` | Create item → 201, or 400 if `price <= 0` / bad data |
| GET | `/api/menu-items/<id>/` | Retrieve one item → 200 or 404 |
| PUT | `/api/menu-items/<id>/` | Update item → 200, 400, or 404 |
| DELETE | `/api/menu-items/<id>/` | Delete item → 204 or 404 |

### Task 3 — Order ViewSet + DefaultRouter + Pagination + Filtering
(requires `Authorization: Token <token>`)

| Method | URL | Description |
|---|---|---|
| GET | `/api/orders/` | List orders, paginated (`PAGE_SIZE=5`); `?status=pending` filters |
| POST | `/api/orders/` | Create an order |
| GET | `/api/orders/<id>/` | Retrieve one order |
| PUT/PATCH | `/api/orders/<id>/` | Update an order |
| DELETE | `/api/orders/<id>/` | Delete an order |

### Task 4 — Token-authenticated order placement
(requires `Authorization: Token <token>`; unauthenticated → 401)

| Method | URL | Description |
|---|---|---|
| POST | `/api/my-orders/` | Place an order as the logged-in user → 201 |
| GET | `/api/my-orders/` | List **only your own** orders → 200 |

### Section C capstone — full CRUD via ModelViewSet + Router for all 3 resources
| Method | URL | Description |
|---|---|---|
| GET/POST | `/api/v2/categories/` | Category CRUD via router |
| GET/POST | `/api/v2/menu-items/` | MenuItem CRUD via router (supports `?search=`) |
| GET/POST | `/api/v2/orders/` | (same as Task 3, registered under `/api/orders/`) |

### Auth
| Method | URL | Description |
|---|---|---|
| POST | `/api/token-auth/` | body: `username`, `password` → returns `{"token": "..."}` |

## Sample requests (evidence in place of Postman screenshots)

```
POST /api/v2/categories/   name=Beverages&description=Cold and hot drinks
-> 201 {"id":1,"name":"Beverages","description":"Cold and hot drinks"}

GET /api/categories/
-> 200 {"count":1,"next":null,"previous":null,"results":[{"id":1,"name":"Beverages","description":"Cold and hot drinks"}]}

POST /api/menu-items/   name=Cold Coffee&price=120&category=1&is_available=true
-> 201 {"id":1,"name":"Cold Coffee","price":"120.00","category":1,"is_available":true}

POST /api/menu-items/   name=Bad Item&price=-5&category=1&is_available=true
-> 400 {"price":["Price must be greater than 0."]}

GET /api/menu-items/999/
-> 404 {"detail":"Menu item not found."}

POST /api/orders/  (Authorization: Token <token>)  customer_name=Rahul&item=Pizza&quantity=2&status=pending
-> 201 {"id":1,"owner":"testuser","customer_name":"Rahul","item":"Pizza","quantity":2,"status":"pending","created_at":"..."}

GET /api/orders/?status=pending  (Authorization: Token <token>)
-> 200 {"count":1,"next":null,"previous":null,"results":[{...status:"pending"...}]}

GET /api/orders/   (no token)
-> 401 {"detail":"Authentication credentials were not provided."}

GET /api/my-orders/   (no token)
-> 401 {"detail":"Authentication credentials were not provided."}

POST /api/my-orders/  (Authorization: Token <token>)  customer_name=Test User&item=Sandwich&quantity=3&status=pending
-> 201 {"id":3,"owner":"testuser", ...}
```

All of the above were run and verified against a live local server — the
exact request/response/status code triples above are the equivalent of
Postman screenshots.

## Section A

See `SECTION_A_CONCEPT_ANSWERS.md` for the 6 written concept answers.

## Section D

See `section_d_ai_learning/` for the prompt, AI's original buggy code, the
corrected version, and notes on the bug (unhandled `ValueError` → 500 on
non-numeric `quantity`, fixed with a `try/except` + upfront field checks).
