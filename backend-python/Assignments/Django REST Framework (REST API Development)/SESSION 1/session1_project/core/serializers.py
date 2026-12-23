from rest_framework import serializers

from .models import CartItem, Order, Playlist, Ticket


class PlaylistSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source="created_by.username")

    class Meta:
        model = Playlist
        fields = ["id", "name", "description", "created_by", "created_at"]


class OrderSerializer(serializers.ModelSerializer):
    customer = serializers.ReadOnlyField(source="customer.username")

    class Meta:
        model = Order
        fields = ["id", "customer", "restaurant_name", "items", "total_price", "created_at"]


class CartItemSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = CartItem
        fields = ["id", "user", "product_name", "quantity", "price", "added_at"]


class TicketSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = Ticket
        fields = ["id", "user", "movie_name", "seat_number", "show_time", "price", "booked_at"]
