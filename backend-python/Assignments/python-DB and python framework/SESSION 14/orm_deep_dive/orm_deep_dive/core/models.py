from django.db import models


# ------------------------------------------------------------------
# Task 1: Restaurant model — filter()
# ------------------------------------------------------------------
class Restaurant(models.Model):
    name = models.CharField(max_length=200)
    cuisine = models.CharField(max_length=100)
    rating = models.DecimalField(max_digits=3, decimal_places=1)  # e.g. 4.5

    def __str__(self):
        return f"{self.name} ({self.cuisine}, {self.rating}★)"


# ------------------------------------------------------------------
# Task 2 uses Django's built-in auth.User model — exclude()
# (nothing to define here, see task2_exclude_users command)
# ------------------------------------------------------------------


# ------------------------------------------------------------------
# Task 3: Movie + Review models — annotate()
# ------------------------------------------------------------------
class Movie(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Review(models.Model):
    movie = models.ForeignKey(Movie, related_name='reviews', on_delete=models.CASCADE)
    reviewer_name = models.CharField(max_length=100)
    comment = models.TextField(blank=True)
    rating = models.PositiveSmallIntegerField(default=5)

    def __str__(self):
        return f"Review of {self.movie.name} by {self.reviewer_name}"


# ------------------------------------------------------------------
# Task 4 & 5: Category + Product models — select_related(), Q(), Paginator
# ------------------------------------------------------------------
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} - ₹{self.price} ({self.category.name})"
