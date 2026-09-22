from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom User model.

    Extends Django's built-in AbstractUser (which already gives us
    username, first_name, last_name, password, is_active, is_staff,
    date_joined, etc.) and adds:

    - a UNIQUE email field (Django's default User allows duplicate emails)
    - a created_at timestamp

    Password hashing is handled automatically by Django's auth system
    (PBKDF2-SHA256 by default) whenever we use `set_password()` /
    `create_user()` -- we never store or compare raw passwords ourselves.
    """
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username
