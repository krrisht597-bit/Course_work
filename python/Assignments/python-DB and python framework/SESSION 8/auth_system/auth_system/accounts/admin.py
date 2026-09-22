from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """Registers our custom User model with the built-in admin UI."""
    model = User
    list_display = ("username", "email", "first_name", "last_name", "is_staff", "date_joined")
