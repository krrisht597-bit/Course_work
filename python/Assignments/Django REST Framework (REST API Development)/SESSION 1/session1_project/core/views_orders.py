"""
Task 2
-------
Implement TokenAuthentication for a /api/orders/ endpoint in a Zomato-style
food ordering app. Generate an auth token for a user using
rest_framework.authtoken and test accessing the endpoint with and without
the token.

How to generate a token for a user:
  Option A (shell):   python manage.py drf_create_token <username>
  Option B (API):      POST /api/auth/token/  {"username": "...", "password": "..."}
                        -> returns {"token": "..."}

Then call this endpoint with header:
  Authorization: Token <the_token_value>
"""

from rest_framework import generics
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from .models import Order
from .serializers import OrderSerializer


class OrderListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/orders/  -> list all orders (requires a valid Token)
    POST /api/orders/  -> place a new order for the logged-in user
    """
    queryset = Order.objects.all().order_by("-created_at")
    serializer_class = OrderSerializer

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)
