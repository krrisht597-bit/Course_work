from rest_framework import serializers
from .models import Category, MenuItem, Order


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

    def validate_name(self, value):
        # Field-level validation: name must not be empty/whitespace
        if not value or not value.strip():
            raise serializers.ValidationError("Category name cannot be empty.")
        return value


class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = ['id', 'name', 'price', 'category', 'is_available']

    def validate_price(self, value):
        # Field-level validation: price must be greater than 0
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than 0.")
        return value

    def validate_name(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Menu item name cannot be empty.")
        return value


class OrderSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Order
        fields = ['id', 'owner', 'customer_name', 'item', 'quantity', 'status', 'created_at']
        read_only_fields = ['id', 'owner', 'created_at']

    def validate_quantity(self, value):
        # Field-level validation: quantity must be >= 1
        if value < 1:
            raise serializers.ValidationError("Quantity must be at least 1.")
        return value

    def validate_customer_name(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Customer name cannot be empty.")
        return value
