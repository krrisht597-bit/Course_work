from django.contrib import admin

from .models import CartItem, Order, Playlist, Ticket, UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "is_premium")
    list_editable = ("is_premium",)


@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ("name", "created_by", "created_at")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "restaurant_name", "total_price", "created_at")


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ("product_name", "user", "quantity", "price", "added_at")


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("movie_name", "user", "seat_number", "show_time", "price", "booked_at")
