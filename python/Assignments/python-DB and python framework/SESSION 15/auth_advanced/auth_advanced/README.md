# Session 15 — Django Authentication (Advanced)

Covers all 5 tasks: `@login_required`, role-based permissions (Seller/Buyer),
group-based admin permissions (MovieCritic/MovieFan), role-based dashboard
redirect, and a Playlist admin page restricted to the 'Admin' group.

## Setup

```bash
pip install -r requirements.txt
python manage.py makemigrations core
python manage.py migrate
python manage.py seed_data      # creates groups, permissions, and demo users
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Demo accounts (password for all: `testpass123`)

| Username | Group | What to test |
|---|---|---|
| `seller_raj` | Seller | Can open `/post-product/`; after login lands on Seller Dashboard |
| `buyer_amit` | Buyer | Cannot open `/post-product/` (redirected to permission-denied page); lands on Buyer Dashboard |
| `critic_neha` | MovieCritic | In `/admin/core/review/` — sees Add/Edit buttons |
| `fan_priya` | MovieFan | In `/admin/core/review/` — can only view, no Add/Edit |
| `admin_vikram` | Admin | Can see & edit `/admin/core/playlist/` |
| `superadmin` | superuser | Full access everywhere (created with `is_superuser=True`) |

## Where each task lives

**Task 1 — `@login_required` on "My Orders"**
- `core/views.py` → `my_orders` (decorated with `@login_required`)
- Try opening `/orders/` while logged out — you're bounced to `/login/`

**Task 2 — Seller/Buyer roles + `can_post_product` permission**
- Custom permission defined in `core/models.py` → `Product.Meta.permissions`
- Granted to the `Seller` group in `seed_data.py`
- Enforced in `core/views.py` → `post_product` via `@permission_required('core.can_post_product', ...)`
- Buyers hitting `/post-product/` land on a friendly "Permission Denied" page

**Task 3 — MovieCritic vs MovieFan groups (Django admin)**
- Groups + permissions set up in `seed_data.py` (`add_review`, `change_review`, `view_review`)
- Django's built-in admin permission system does the rest automatically —
  no custom code needed in `admin.py` for `Review`

**Task 4 — Role-based dashboard after login**
- `LOGIN_REDIRECT_URL = 'dashboard'` in `settings.py`
- `core/views.py` → `dashboard_redirect` checks `request.user.groups` and
  sends Sellers to `seller_dashboard`, Buyers to `buyer_dashboard`

**Task 5 — Playlist admin restricted to the 'Admin' group**
- `core/admin.py` → `PlaylistAdmin` overrides `has_view_permission`,
  `has_add_permission`, `has_change_permission`, `has_delete_permission`,
  `has_module_permission`, all checking `request.user.groups.filter(name='Admin')`
- Any staff user outside that group hitting `/admin/core/playlist/` gets
  Django's built-in permission-denied page
