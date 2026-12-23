from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Restaurant, Movie, Review, Category, Product


class Command(BaseCommand):
    help = "Seeds sample data used by all 5 ORM tasks"

    def handle(self, *args, **options):
        # ---------------- Task 1: Restaurants ----------------
        Restaurant.objects.all().delete()
        restaurants = [
            ("Golden Dragon", "Chinese", 4.5),
            ("Wok This Way", "Chinese", 4.2),
            ("Noodle House", "Chinese", 3.8),
            ("Spice Route", "Indian", 4.7),
            ("Pizza Planet", "Italian", 4.1),
            ("Sushi Central", "Japanese", 4.9),
        ]
        for name, cuisine, rating in restaurants:
            Restaurant.objects.create(name=name, cuisine=cuisine, rating=rating)
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(restaurants)} restaurants"))

        # ---------------- Task 2: Users ----------------
        User.objects.filter(is_superuser=False).delete()
        users = [
            ("amit_k", "amit.k@gmail.com"),
            ("priya_s", "priya.s@gmail.com"),
            ("rahul_verma", "rahul@yahoo.com"),
            ("sneha_p", "sneha.p@outlook.com"),
            ("vikram_j", "vikram.j@gmail.com"),
            ("neha_r", "neha.r@rediffmail.com"),
        ]
        for username, email in users:
            User.objects.create_user(username=username, email=email, password="testpass123")
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(users)} users"))

        # ---------------- Task 3: Movies + Reviews ----------------
        Review.objects.all().delete()
        Movie.objects.all().delete()
        movie_data = {
            "Pathaan": ["Loved it!", "Great action", "Bit long but fun"],
            "12th Fail": ["Inspiring", "Best movie this year", "Made me cry", "Must watch"],
            "Jawan": ["SRK is back!", "Good but predictable"],
            "Animal": [],
        }
        for movie_name, comments in movie_data.items():
            movie = Movie.objects.create(name=movie_name)
            for i, comment in enumerate(comments):
                Review.objects.create(
                    movie=movie,
                    reviewer_name=f"Reviewer{i+1}",
                    comment=comment,
                    rating=4,
                )
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(movie_data)} movies with reviews"))

        # ---------------- Task 4 & 5: Categories + Products ----------------
        Product.objects.all().delete()
        Category.objects.all().delete()

        electronics = Category.objects.create(name="Electronics")
        fashion = Category.objects.create(name="Fashion")
        home = Category.objects.create(name="Home & Kitchen")
        books = Category.objects.create(name="Books")

        products = [
            ("Samsung Galaxy M14", 12999, electronics),
            ("boAt Airdopes 141", 899, electronics),
            ("Noise ColorFit Pro 4", 1999, electronics),
            ("HP 15s Laptop", 42990, electronics),
            ("USB-C Cable", 199, electronics),
            ("Men's Cotton T-Shirt", 499, fashion),
            ("Women's Kurti", 799, fashion),
            ("Running Shoes", 1499, fashion),
            ("Non-stick Pan", 899, home),
            ("LED Study Lamp", 599, home),
            ("Water Bottle 1L", 249, home),
            ("Atomic Habits", 399, books),
            ("Django for Beginners", 899, books),
            ("Python Crash Course", 799, books),
        ]
        for name, price, category in products:
            Product.objects.create(name=name, price=price, category=category)
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(products)} products across 4 categories"))

        self.stdout.write(self.style.SUCCESS("\nAll sample data seeded successfully!"))
