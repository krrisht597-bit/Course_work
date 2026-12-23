from django.core.management.base import BaseCommand
from django.db import connection, reset_queries
from django.conf import settings
from core.models import Product


class Command(BaseCommand):
    help = "Task 4: Use select_related() to fetch all products with their categories in a single query"

    def handle(self, *args, **options):
        settings.DEBUG = True  # needed so connection.queries records anything
        reset_queries()

        # ------------------------------------------------------------
        # The actual ORM query for Task 4
        # Without select_related(), accessing product.category.name would
        # trigger a *separate* query for every single product (N+1 problem).
        # select_related() performs a SQL JOIN so it's all fetched at once.
        # ------------------------------------------------------------
        products = Product.objects.select_related('category').all()

        self.stdout.write(self.style.SUCCESS("\nProducts with their categories:\n"))
        for p in products:
            self.stdout.write(f"  - {p.name}  →  {p.category.name}")

        self.stdout.write(self.style.WARNING(
            f"\nQuery used: Product.objects.select_related('category').all()"
        ))
        self.stdout.write(self.style.WARNING(
            f"Total SQL queries executed: {len(connection.queries)} "
            f"(would have been {products.count() + 1} without select_related)"
        ))
