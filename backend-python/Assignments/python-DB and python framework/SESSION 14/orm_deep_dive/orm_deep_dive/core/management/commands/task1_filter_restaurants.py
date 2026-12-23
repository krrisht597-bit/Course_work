from django.core.management.base import BaseCommand
from core.models import Restaurant


class Command(BaseCommand):
    help = "Task 1: Use filter() to get all Chinese restaurants with rating > 4"

    def handle(self, *args, **options):
        # ------------------------------------------------------------
        # The actual ORM query for Task 1
        # ------------------------------------------------------------
        restaurants = Restaurant.objects.filter(cuisine='Chinese', rating__gt=4)

        self.stdout.write(self.style.SUCCESS(
            f"\nChinese restaurants with rating > 4  (found {restaurants.count()}):\n"
        ))
        for r in restaurants:
            self.stdout.write(f"  - {r.name}  |  {r.cuisine}  |  {r.rating}★")

        self.stdout.write(self.style.WARNING(
            "\nQuery used: Restaurant.objects.filter(cuisine='Chinese', rating__gt=4)"
        ))
