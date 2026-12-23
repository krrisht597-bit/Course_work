from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Room, Booking, Food,Order, OrderItem


class RoomSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)

    class Meta:
        model = Room
        fields = '__all__'

class BookingSerializer(serializers.ModelSerializer):

    id = serializers.CharField(read_only=True)

    # User automatically backend se set hoga
    user = serializers.PrimaryKeyRelatedField(
        read_only=True
    )

    # Frontend room ID bhejega
    room = serializers.CharField(
        write_only=True
    )
    
    user = serializers.CharField(source="user_id", read_only=True)   # <-- ye nayi line
    
    class Meta:
        model = Booking

        fields = [
            "id",
            "user",
            "guest_name",
            "guest_email",
            "room",
            "check_in",
            "check_out",
            "guests",
            "status",
        ]

    def validate_room(self, value):

        try:
            return Room.objects.get(id=value)

        except Room.DoesNotExist:

            raise serializers.ValidationError(
                "Room not found"
            )

    def to_representation(self, instance):

        data = super().to_representation(instance)

        data["room"] = {
            "id": str(instance.room.id),
            "room_number": instance.room.room_number,
            "room_type": instance.room.room_type
        }

        return data

class FoodSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)

    class Meta:
        model = Food
        fields = '__all__'


class OrderItemSerializer(serializers.ModelSerializer):

    id = serializers.CharField(read_only=True)

    food = serializers.CharField()

    class Meta:
        model = OrderItem
        fields = [
            "id",
            "food",
            "quantity",
            "price"
        ]

    def validate_food(self, value):

        try:

            return Food.objects.get(id=value)

        except Food.DoesNotExist:

            raise serializers.ValidationError(
                "Food not found"
            )


class OrderSerializer(serializers.ModelSerializer):

    id = serializers.CharField(read_only=True)

    items = OrderItemSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Order

        fields = [
            "id",
            "customer_name",
            "customer_phone",
            "customer_email",
            "booking_id",
            "room_number",
            "total",
            "payment_method",
            "payment_status",
            "order_status",
            "created_at",
            "items"
        ]


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"]
        )

        return user