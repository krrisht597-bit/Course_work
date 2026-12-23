from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    """
    Extra profile info for a user. Used for Task 4's custom
    IsPremiumUser permission (BookMyShow-style ticket booking).
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    is_premium = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} (premium={self.is_premium})"


# ---------------------------------------------------------------------------
# Task 1: Music app - Playlist (BasicAuthentication)
# ---------------------------------------------------------------------------
class Playlist(models.Model):
    name = models.CharField(max_length=150)
    description = models.CharField(max_length=255, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name="playlists")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# ---------------------------------------------------------------------------
# Task 2: Zomato-style food ordering app - Order (TokenAuthentication)
# ---------------------------------------------------------------------------
class Order(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    restaurant_name = models.CharField(max_length=150)
    items = models.CharField(max_length=255, help_text="Comma separated food items")
    total_price = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.restaurant_name}"


# ---------------------------------------------------------------------------
# Task 3: Flipkart-style shopping app - CartItem (SessionAuthentication)
# ---------------------------------------------------------------------------
class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="cart_items")
    product_name = models.CharField(max_length=150)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product_name} x{self.quantity} ({self.user.username})"


# ---------------------------------------------------------------------------
# Task 4: BookMyShow-style ticket booking - Ticket (custom IsPremiumUser)
# ---------------------------------------------------------------------------
class Ticket(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tickets")
    movie_name = models.CharField(max_length=150)
    seat_number = models.CharField(max_length=10)
    show_time = models.CharField(max_length=50, help_text="e.g. '7:30 PM'")
    price = models.DecimalField(max_digits=8, decimal_places=2)
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.movie_name} - Seat {self.seat_number}"
