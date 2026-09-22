from rest_framework import serializers
from .models import Restaurant


class RestaurantSerializer(serializers.ModelSerializer):
    """
    Task 2: ModelSerializer for the Restaurant model.
    Converts Restaurant model instances to JSON and vice versa.
    """

    class Meta:
        model = Restaurant
        fields = ['id', 'name', 'cuisine', 'rating']
