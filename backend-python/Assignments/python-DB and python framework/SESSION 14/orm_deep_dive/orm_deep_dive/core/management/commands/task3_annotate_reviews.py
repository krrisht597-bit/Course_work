from django.core.management.base import BaseCommand
from django.db.models import Count
from core.models import Movie


class Command(BaseCommand):
    help = "Task 3: Use annotate() to count the number of reviews for each Movie"

    def handle(self, *args, **options):
        # ------------------------------------------------------------
        # The actual ORM query for Task 3
        # annotate() adds a computed field (review_count) to each Movie
        # object, calculated via a single SQL GROUP BY + COUNT.
        # ------------------------------------------------------------
        movies = Movie.objects.annotate(review_count=Count('reviews'))

        self.stdout.write(self.style.SUCCESS("\nReview count per movie:\n"))
        for movie in movies:
            self.stdout.write(f"  - {movie.name}: {movie.review_count} review(s)")

        self.stdout.write(self.style.WARNING(
            "\nQuery used: Movie.objects.annotate(review_count=Count('reviews'))"
        ))
