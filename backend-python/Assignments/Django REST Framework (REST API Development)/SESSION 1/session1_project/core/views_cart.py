"""
Task 3
-------
Set up SessionAuthentication for a /api/cart/ endpoint in a Flipkart-style
shopping app. Allow only logged-in users to add items to their cart, and
return a 403 Forbidden error for unauthenticated users.

Hint: Use the IsAuthenticated permission class.

Note on status codes:
SessionAuthentication does not send a "WWW-Authenticate" header (it's meant
for the browsable API / same-site browser clients, not machine clients), so
when combined with IsAuthenticated, DRF correctly responds with
403 Forbidden (not 401) for unauthenticated requests - exactly what this
task asks for.
"""

from rest_framework import generics
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticated

from .models import CartItem
from .serializers import CartItemSerializer


class CartListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/cart/  -> list items in the logged-in user's cart
    POST /api/cart/  -> add an item to the logged-in user's cart

    Unauthenticated requests receive 403 Forbidden.
    """
    serializer_class = CartItemSerializer

    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CartItem.objects.filter(user=self.request.user).order_by("-added_at")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
