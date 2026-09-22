from rest_framework import serializers


# ---------------------------------------------------------------------------
# Task 5: Basic Serializer for a Zomato-style Restaurant object
#
# Prompt given to the AI tool (ChatGPT / Copilot):
# "Write a basic Django REST Framework Serializer class called
#  RestaurantSerializer for a Zomato-style Restaurant object with two
#  fields: name (a string) and cuisine (a string). Use serializers.Serializer
#  (not ModelSerializer), and include create() and update() methods."
# ---------------------------------------------------------------------------

class RestaurantSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    cuisine = serializers.CharField(max_length=100)

    def create(self, validated_data):
        """
        Create and return a new Restaurant instance, given the validated data.
        (Since there is no model yet, this simply returns the data as a dict.)
        """
        return validated_data

    def update(self, instance, validated_data):
        """
        Update and return an existing Restaurant instance, given the
        validated data.
        """
        instance['name'] = validated_data.get('name', instance.get('name'))
        instance['cuisine'] = validated_data.get('cuisine', instance.get('cuisine'))
        return instance
