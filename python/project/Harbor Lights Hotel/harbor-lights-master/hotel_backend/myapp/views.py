from django.contrib.auth.models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Room, Booking, Food, Order, OrderItem
from .serializers import (
    RoomSerializer,
    BookingSerializer,
    FoodSerializer,
    OrderSerializer,
)


# =========================================================
# ROOM API
# =========================================================

class RoomAPI(APIView):

    def get(self, request):
        rooms = Room.objects.all()
        serializer = RoomSerializer(rooms, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_authenticated:
            return Response(
                {"message": "Login required"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        serializer = RoomSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class RoomById(APIView):

    def get(self, request, id):
        try:
            room = Room.objects.get(id=id)
        except Room.DoesNotExist:
            return Response(
                {"message": "Room not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = RoomSerializer(room)
        return Response(serializer.data)

    def put(self, request, id):

        if not request.user.is_authenticated:
            return Response(
                {"message": "Login required"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        try:
            room = Room.objects.get(id=id)
        except Room.DoesNotExist:
            return Response(
                {"message": "Room not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = RoomSerializer(
            room,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, id):

        if not request.user.is_authenticated:
            return Response(
                {"message": "Login required"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        try:
            room = Room.objects.get(id=id)
        except Room.DoesNotExist:
            return Response(
                {"message": "Room not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        room.delete()

        return Response(
            {"message": "Room deleted successfully"},
            status=status.HTTP_200_OK
        )


# =========================================================
# BOOKING API
# =========================================================

class BookingAPI(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        bookings = Booking.objects.filter(
            user=request.user
        )

        serializer = BookingSerializer(
            bookings,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):

        data = request.data.copy()

        room_id = data.get("room")

        if not room_id:
            return Response(
                {"message": "Room is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            room = Room.objects.get(id=room_id)
        except Room.DoesNotExist:
            return Response(
                {"message": "Room not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        check_in = data.get("check_in")
        check_out = data.get("check_out")

        if not check_in or not check_out:
            return Response(
                {"message": "Check-in and check-out are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        existing_booking = Booking.objects.filter(
            room=room,
            check_in__lt=check_out,
            check_out__gt=check_in,
            status="Booked"
        ).exists()

        if existing_booking:
            return Response(
                {"message": "Room is already booked for these dates"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = BookingSerializer(data=data)

        if serializer.is_valid():

            booking = serializer.save(
                user=request.user,
                room=room
            )

            return Response(
                BookingSerializer(booking).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class BookingById(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, id):

        try:
            booking = Booking.objects.get(
                id=id,
                user=request.user
            )
        except Booking.DoesNotExist:
            return Response(
                {"message": "Booking not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = BookingSerializer(booking)

        return Response(serializer.data)

    def put(self, request, id):

        try:
            booking = Booking.objects.get(
                id=id,
                user=request.user
            )
        except Booking.DoesNotExist:
            return Response(
                {"message": "Booking not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = BookingSerializer(
            booking,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, id):

        try:
            booking = Booking.objects.get(
                id=id,
                user=request.user
            )
        except Booking.DoesNotExist:
            return Response(
                {"message": "Booking not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        booking.delete()

        return Response(
            {"message": "Booking deleted successfully"},
            status=status.HTTP_200_OK
        )


class BookingCancelAPI(APIView):

    permission_classes = [IsAuthenticated]

    def put(self, request, id):

        try:
            booking = Booking.objects.get(
                id=id,
                user=request.user
            )
        except Booking.DoesNotExist:
            return Response(
                {"message": "Booking not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        booking.status = "Cancelled"
        booking.save()

        return Response({
            "message": "Booking cancelled successfully"
        })


# =========================================================
# ADMIN BOOKING API
# =========================================================

class AdminBookingAPI(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if not request.user.is_staff:
            return Response(
                {"message": "Admin access required"},
                status=status.HTTP_403_FORBIDDEN
            )

        bookings = Booking.objects.all()

        serializer = BookingSerializer(
            bookings,
            many=True
        )

        return Response(serializer.data)


class AdminBookingByIdAPI(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, id):

        if not request.user.is_staff:
            return Response(
                {"message": "Admin access required"},
                status=status.HTTP_403_FORBIDDEN
            )

        try:
            booking = Booking.objects.get(id=id)
        except Booking.DoesNotExist:
            return Response(
                {"message": "Booking not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        booking.delete()

        return Response({
            "message": "Booking deleted successfully"
        })

    def get(self, request, id):

        if not request.user.is_staff:
            return Response(
                {"message": "Admin access required"},
                status=status.HTTP_403_FORBIDDEN
            )

        try:
            booking = Booking.objects.get(id=id)
        except Booking.DoesNotExist:
            return Response(
                {"message": "Booking not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = BookingSerializer(booking)

        return Response(serializer.data)


# =========================================================
# FOOD API
# =========================================================

class FoodAPI(APIView):

    def get(self, request):

        foods = Food.objects.all()

        serializer = FoodSerializer(
            foods,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):

        if not request.user.is_authenticated:
            return Response(
                {"message": "Login required"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        serializer = FoodSerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class FoodById(APIView):

    def get(self, request, id):

        try:
            food = Food.objects.get(id=id)
        except Food.DoesNotExist:
            return Response(
                {"message": "Food not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = FoodSerializer(food)

        return Response(serializer.data)

    def put(self, request, id):

        if not request.user.is_authenticated:
            return Response(
                {"message": "Login required"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        try:
            food = Food.objects.get(id=id)
        except Food.DoesNotExist:
            return Response(
                {"message": "Food not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = FoodSerializer(
            food,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, id):

        if not request.user.is_authenticated:
            return Response(
                {"message": "Login required"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        try:
            food = Food.objects.get(id=id)
        except Food.DoesNotExist:
            return Response(
                {"message": "Food not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        food.delete()

        return Response({
            "message": "Food deleted successfully"
        })


# =========================================================
# ORDER API
# =========================================================

class OrderAPI(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        orders = Order.objects.all()

        serializer = OrderSerializer(
            orders,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):

        data = request.data

        items = data.get("items", [])

        if not items:
            return Response(
                {"message": "Order items are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        total = 0

        for item in items:

            food_id = item.get("id")
            quantity = int(item.get("quantity", 1))

            try:
                food = Food.objects.get(id=food_id)
            except Food.DoesNotExist:
                return Response(
                    {"message": f"Food {food_id} not found"},
                    status=status.HTTP_404_NOT_FOUND
                )

            total += float(food.price) * quantity

        order = Order.objects.create(
            customer_name=data.get("customer_name", ""),
            customer_phone=data.get("customer_phone", ""),
            customer_email=data.get("customer_email", ""),
            booking_id=data.get("booking_id", ""),
            room_number=data.get("room_number", ""),
            total=total,
            payment_method=data.get(
                "payment_method",
                "Dummy Payment"
            ),
            payment_status=data.get(
                "payment_status",
                "Pending"
            ),
            order_status=data.get(
                "order_status",
                "Pending"
            )
        )

        for item in items:

            food = Food.objects.get(
                id=item.get("id")
            )

            quantity = int(
                item.get("quantity", 1)
            )

            OrderItem.objects.create(
                order=order,
                food=food,
                quantity=quantity,
                price=food.price
            )

        serializer = OrderSerializer(order)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )


class OrderByIdAPI(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, id):

        try:
            order = Order.objects.get(id=id)
        except Order.DoesNotExist:
            return Response(
                {"message": "Order not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = OrderSerializer(order)

        return Response(serializer.data)

    def delete(self, request, id):

        try:
            order = Order.objects.get(id=id)
        except Order.DoesNotExist:
            return Response(
                {"message": "Order not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        order.delete()

        return Response({
            "message": "Order deleted successfully"
        })


# =========================================================
# ADMIN ORDER API
# =========================================================

class AdminOrderAPI(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if not request.user.is_staff:
            return Response(
                {"message": "Admin access required"},
                status=status.HTTP_403_FORBIDDEN
            )

        orders = Order.objects.all()

        serializer = OrderSerializer(
            orders,
            many=True
        )

        return Response(serializer.data)


# =========================================================
# REGISTER
# =========================================================

class RegisterAPI(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")

        if not username or not password:
            return Response(
                {"message": "Username and password required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if User.objects.filter(
            username=username
        ).exists():

            return Response(
                {"message": "Username already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return Response({
            "message": "Registration successful"
        }, status=status.HTTP_201_CREATED)


# =========================================================
# LOGIN
# =========================================================

class LoginAPI(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        from django.contrib.auth import authenticate

        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        if user is None:
            return Response(
                {"message": "Invalid username or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        refresh = RefreshToken.for_user(user)

        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "username": user.username,
            "is_staff": user.is_staff
        })