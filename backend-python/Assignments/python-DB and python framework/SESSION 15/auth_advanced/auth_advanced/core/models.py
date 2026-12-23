from django.db import models
from django.contrib.auth.models import User


# ------------------------------------------------------------------
# Task 1: Order model — "My Orders" page, @login_required
# ------------------------------------------------------------------
class Order(models.Model):
    user = models.ForeignKey(User, related_name='orders', on_delete=models.CASCADE)
    item_name = models.CharField(max_length=200)
    status = models.CharField(max_length=50, default='Delivered')
    ordered_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.item_name} ({self.user.username})"


# ------------------------------------------------------------------
# Task 2 & 4: Product model — Seller/Buyer roles, custom permission
# ------------------------------------------------------------------
class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    seller = models.ForeignKey(User, related_name='products', on_delete=models.CASCADE)
    created_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Custom permission used to restrict the "Post Product" page to Sellers
        permissions = [
            ("can_post_product", "Can post a new product (Seller role)"),
        ]

    def __str__(self):
        return f"{self.name} - ₹{self.price}"


# ------------------------------------------------------------------
# Task 3: Movie + Review — MovieCritic (add/edit) vs MovieFan (view only)
# ------------------------------------------------------------------
class Movie(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title


class Review(models.Model):
    movie = models.ForeignKey(Movie, related_name='reviews', on_delete=models.CASCADE)
    reviewer = models.ForeignKey(User, related_name='reviews', on_delete=models.CASCADE)
    comment = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5)

    def __str__(self):
        return f"Review of {self.movie.title} by {self.reviewer.username}"


# ------------------------------------------------------------------
# Task 5: Playlist model — admin access restricted to 'Admin' group
# ------------------------------------------------------------------
class Playlist(models.Model):
    name = models.CharField(max_length=200)
    owner = models.ForeignKey(User, related_name='playlists', on_delete=models.CASCADE)
    song_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name
