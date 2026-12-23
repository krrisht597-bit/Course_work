import re

from django.contrib.auth import authenticate
from django.core.exceptions import ValidationError

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status

from .models import Room, Booking, Food, Order, OrderItem
from .serializers import (
    RoomSerializer,
    BookingSerializer,
    FoodSerializer,
    OrderSerializer,
    RegisterSerializer,
)


# =========================================================
# ROOM API
# =========================================================

class RoomAPI(APIView):
    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]

    def get(self, request):
        rooms = Room.objects.all()
        return Response(RoomSerializer(rooms, many=True).data)

    def post(self, request):
        serializer = RoomSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# =========================================================
# ROOM BY ID
# =========================================================

class RoomById(APIView):
    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]

    def get(self, request, id):
        try:
            room = Room.objects.get(id=id)
        except (Room.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Room not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(RoomSerializer(room).data)

    def put(self, request, id):
        try:
            room = Room.objects.get(id=id)
        except (Room.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Room not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = RoomSerializer(room, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        try:
            room = Room.objects.get(id=id)
        except (Room.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Room not found"}, status=status.HTTP_404_NOT_FOUND)

        room.delete()
        return Response({"message": "Room deleted successfully"})


# =========================================================
# BOOKING API
# =========================================================

class BookingAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        bookings = Booking.objects.filter(user=request.user)
        return Response(BookingSerializer(bookings, many=True).data)

    def post(self, request):
        serializer = BookingSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        room = serializer.validated_data["room"]
        check_in = serializer.validated_data["check_in"]
        check_out = serializer.validated_data["check_out"]

        existing_booking = Booking.objects.filter(
            room=room,
            check_in__lt=check_out,
            check_out__gt=check_in,
        ).exclude(status__iexact="Cancelled").first()

        if existing_booking:
            return Response(
                {"message": "This room is already booked."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        booking = serializer.save(user=request.user)
        return Response(BookingSerializer(booking).data, status=status.HTTP_201_CREATED)


# =========================================================
# BOOKING BY ID
# =========================================================

class BookingById(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        try:
            booking = Booking.objects.get(id=id, user=request.user)
        except (Booking.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(BookingSerializer(booking).data)

    def put(self, request, id):
        try:
            booking = Booking.objects.get(id=id, user=request.user)
        except (Booking.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = BookingSerializer(booking, data=request.data)
        if serializer.is_valid():
            # Prevent changing ownership through submitted data.
            serializer.save(user=request.user)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        try:
            booking = Booking.objects.get(id=id, user=request.user)
        except (Booking.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)

        booking.delete()
        return Response({"message": "Booking deleted successfully"})


# =========================================================
# CUSTOMER INFO BY ROOM NUMBER / ROOM ID
# =========================================================

class RoomCustomerInfoAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        room_lookup = request.query_params.get("room_id", "").strip()

        if not room_lookup:
            return Response(
                {"found": False, "message": "Please enter a Room ID or Room Number."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # First: exact Room.room_number match.
        room = Room.objects.filter(room_number__iexact=room_lookup).first()

        # Second: allow a display label such as "Ivory Haven - Room 106"
        # to match a database room_number stored as "106" or "Room 106".
        if room is None:
            match = re.search(r"(\d+)\s*$", room_lookup)
            if match:
                number = match.group(1)
                room = Room.objects.filter(room_number__iexact=number).first()
                if room is None:
                    room = Room.objects.filter(room_number__iexact=f"Room {number}").first()

        # Third: a fully numeric input can be a database primary key.
        if room is None and room_lookup.isdigit():
            try:
                room = Room.objects.filter(pk=int(room_lookup)).first()
            except (TypeError, ValueError):
                room = None

        if room is None:
            return Response(
                {
                    "found": False,
                    "message": "Room not found. Check the room number saved in the database.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        # Only the authenticated user's own booking is eligible.
        booking = Booking.objects.filter(
            room=room,
            user=request.user,
        ).exclude(
            status__iexact="Cancelled"
        ).order_by("-check_in").first()

        if booking is None:
            return Response(
                {
                    "found": False,
                    "message": (
                        f"Room {room.room_number} was found, but no non-cancelled "
                        "booking for this room is linked to your account."
                    ),
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(
            {
                "found": True,
                "room": {
                    "id": str(room.id),
                    "room_number": room.room_number,
                    "room_type": room.room_type,
                    "price": str(room.price),
                },
                "customer": {
                    "booking_id": str(booking.id),
                    "full_name": booking.guest_name,
                    "email": booking.guest_email,
                    "check_in": str(booking.check_in),
                    "check_out": str(booking.check_out),
                    "guests": booking.guests,
                    "status": booking.status,
                },
            },
            status=status.HTTP_200_OK,
        )


# =========================================================
# CANCEL BOOKING
# =========================================================

class BookingCancelAPI(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, id):
        try:
            booking = Booking.objects.get(id=id, user=request.user)
        except (Booking.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)

        if booking.status.lower() == "cancelled":
            return Response(
                {"message": "Booking is already cancelled."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        booking.status = "Cancelled"
        booking.save(update_fields=["status"])
        return Response(
            {
                "message": "Booking cancelled successfully.",
                "booking_id": str(booking.id),
                "status": booking.status,
            }
        )


# =========================================================
# FOOD API
# =========================================================

class FoodAPI(APIView):
    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]

    def get(self, request):
        foods = Food.objects.all()
        return Response(FoodSerializer(foods, many=True).data)

    def post(self, request):
        serializer = FoodSerializer(data=request.data)
        if serializer.is_valid():
            food = serializer.save()
            return Response(FoodSerializer(food).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# =========================================================
# FOOD BY ID
# =========================================================

class FoodById(APIView):
    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]

    def get(self, request, id):
        try:
            food = Food.objects.get(id=id)
        except (Food.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Food not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(FoodSerializer(food).data)

    def put(self, request, id):
        try:
            food = Food.objects.get(id=id)
        except (Food.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Food not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = FoodSerializer(food, data=request.data)
        if serializer.is_valid():
            food = serializer.save()
            return Response(FoodSerializer(food).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        try:
            food = Food.objects.get(id=id)
        except (Food.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Food not found"}, status=status.HTTP_404_NOT_FOUND)

        food.delete()
        return Response({"message": "Food deleted successfully."})


# =========================================================
# ORDER API
# =========================================================

class OrderAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Return only this user's orders if Order has a user field.
        # The supplied model snippet did not establish that relationship,
        # so keep the existing behavior here.
        orders = Order.objects.all()
        return Response(OrderSerializer(orders, many=True).data)

    def post(self, request):
        data = request.data
        items = data.get("items", [])

        if not items:
            return Response(
                {"message": "Order must contain at least one food item."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        customer_name = data.get("customer_name")
        customer_email = data.get("customer_email")

        if not customer_name:
            return Response({"message": "Customer name is required."}, status=status.HTTP_400_BAD_REQUEST)
        if not customer_email:
            return Response({"message": "Customer email is required."}, status=status.HTTP_400_BAD_REQUEST)

        booking_id = data.get("booking_id")
        room_number = data.get("room_number")

        # Validate that the submitted booking belongs to the current user.
        booking = None
        if booking_id:
            try:
                booking = Booking.objects.get(id=booking_id, user=request.user)
            except (Booking.DoesNotExist, ValueError, TypeError):
                return Response(
                    {"message": "Booking not found on your account."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Use authoritative details from the booking, not client-submitted names.
            customer_name = booking.guest_name
            customer_email = booking.guest_email
            room_number = booking.room.room_number

        order = Order.objects.create(
            customer_name=customer_name,
            customer_email=customer_email,
            customer_phone=data.get("customer_phone", ""),
            booking_id=str(booking.id) if booking else (booking_id or ""),
            room_number=room_number or "",
            total=0,
            payment_method=data.get("payment_method", "Dummy Payment"),
            payment_status=data.get("payment_status", "Pending"),
            order_status=data.get("order_status", "Pending"),
        )

        calculated_total = 0

        for item in items:
            food_id = item.get("id")
            try:
                quantity = int(item.get("quantity", 1))
            except (TypeError, ValueError):
                order.delete()
                return Response({"message": "Invalid item quantity."}, status=status.HTTP_400_BAD_REQUEST)

            if quantity < 1 or quantity > 50:
                order.delete()
                return Response({"message": "Item quantity must be between 1 and 50."}, status=status.HTTP_400_BAD_REQUEST)

            try:
                food = Food.objects.get(id=food_id)
            except (Food.DoesNotExist, ValueError, TypeError):
                order.delete()
                return Response(
                    {"message": f"Food not found: {food_id}"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            if not food.is_available:
                order.delete()
                return Response(
                    {"message": f"{food.name} is not available."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            item_total = food.price * quantity
            calculated_total += item_total

            OrderItem.objects.create(
                order=order,
                food=food,
                quantity=quantity,
                price=food.price,
            )

        order.total = calculated_total
        order.save(update_fields=["total"])
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)


# =========================================================
# ORDER BY ID
# =========================================================

class OrderByIdAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        try:
            order = Order.objects.get(id=id)
        except (Order.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Order not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(OrderSerializer(order).data)

    def put(self, request, id):
        try:
            order = Order.objects.get(id=id)
        except (Order.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Order not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = OrderSerializer(order, data=request.data, partial=True)
        if serializer.is_valid():
            order = serializer.save()
            return Response(OrderSerializer(order).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        try:
            order = Order.objects.get(id=id)
        except (Order.DoesNotExist, ValueError, TypeError):
            return Response({"message": "Order not found"}, status=status.HTTP_404_NOT_FOUND)

        order.delete()
        return Response({"message": "Order deleted successfully."})


# =========================================================
# REGISTER
# =========================================================

class RegisterAPI(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(
                {
                    "message": "User registered successfully",
                    "username": user.username,
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# =========================================================
# LOGIN
# =========================================================

class LoginAPI(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(username=username, password=password)
        if user is None:
            return Response(
                {"message": "Invalid username or password"},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        refresh = RefreshToken.for_user(user)
        return Response(
            {
                "message": "Login successful",
                "access": str(refresh.access_token),
                "refresh": str(refresh),
            }
        )


# =========================================================
# ADMIN: ALL BOOKINGS
# =========================================================

class AdminBookingAPI(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        bookings = Booking.objects.all()
        return Response(BookingSerializer(bookings, many=True).data)


# =========================================================
# ADMIN: SINGLE BOOKING
# =========================================================

class AdminBookingByIdAPI(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request, id):
        try:
            booking = Booking.objects.get(id=id)
        except (Booking.DoesNotExist, ValueError, TypeError, ValidationError):
            return Response({"message": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(BookingSerializer(booking).data)

    def put(self, request, id):
        try:
            booking = Booking.objects.get(id=id)
        except (Booking.DoesNotExist, ValueError, TypeError, ValidationError):
            return Response({"message": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = BookingSerializer(booking, data=request.data, partial=True)
        if serializer.is_valid():
            booking = serializer.save()
            return Response(BookingSerializer(booking).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        try:
            booking = Booking.objects.get(id=id)
        except (Booking.DoesNotExist, ValueError, TypeError, ValidationError):
            return Response({"message": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)

        booking.delete()
        return Response({"message": "Booking deleted successfully"})


# =========================================================
# ADMIN: ALL ORDERS
# =========================================================

class AdminOrderAPI(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        orders = Order.objects.all()
        return Response(OrderSerializer(orders, many=True).data)
