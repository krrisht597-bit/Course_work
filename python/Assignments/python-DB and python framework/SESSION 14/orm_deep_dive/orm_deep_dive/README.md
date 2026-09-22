# Session 14 — Django ORM: QuerySet Deep Dive

Covers all 5 tasks: `filter()`, `exclude()`, `annotate()`, `select_related()`, `Q()` + Pagination.

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data          # populates sample data for all 5 tasks
```

## Run each task (management commands print the results + the query used)

```bash
python manage.py task1_filter_restaurants
python manage.py task2_exclude_users
python manage.py task3_annotate_reviews
python manage.py task4_select_related_products
python manage.py task5_q_objects_paginate --page 1
python manage.py task5_q_objects_paginate --page 2
```

## Or explore interactively in the Django shell (as the task sheet suggests for Task 2)

```bash
python manage.py shell
```
```python
from django.contrib.auth.models import User
from core.models import Restaurant, Movie, Review, Category, Product
from django.db.models import Q, Count

# Task 1: filter()
Restaurant.objects.filter(cuisine='Chinese', rating__gt=4)

# Task 2: exclude() with __contains
User.objects.exclude(email__contains='gmail.com')

# Task 3: annotate()
Movie.objects.annotate(review_count=Count('reviews'))

# Task 4: select_related()
Product.objects.select_related('category').all()

# Task 5: Q() objects
Product.objects.filter(Q(category__name='Electronics') | Q(price__lt=1000))
```

## Also browsable on the web (visual versions of Tasks 1, 3 and 5)

```bash
python manage.py runserver
```
- `/` — home page linking to everything
- `/restaurants/` — Task 1 results
- `/movies/` — Task 3 results
- `/products/` — Task 5 results, paginated 5 per page with page links

## Where each task lives

| Task | ORM concept | File |
|---|---|---|
| 1 | `filter()` | `core/management/commands/task1_filter_restaurants.py` |
| 2 | `exclude()` + `__contains` | `core/management/commands/task2_exclude_users.py` |
| 3 | `annotate()` + `Count` | `core/management/commands/task3_annotate_reviews.py` |
| 4 | `select_related()` | `core/management/commands/task4_select_related_products.py` |
| 5 | `Q()` + `Paginator` | `core/management/commands/task5_q_objects_paginate.py` |

Models: `core/models.py` (`Restaurant`, `Movie`, `Review`, `Category`, `Product`; Task 2 uses Django's
built-in `auth.User`).
