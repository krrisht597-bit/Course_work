"""
Task 4
-------
Create a custom permission class IsPremiumUser for a BookMyShow-style
ticket booking API. Only users with is_premium=True should be able to
access /api/tickets/. Apply this permission to the view and test with
both premium and non-premium users.

is_premium lives on core.models.UserProfile (linked 1-to-1 with User).
See core/permissions.py for the IsPremiumUser implementation.
"""

from rest_framework import generics
from rest_framework.authentication import SessionAuthentication, TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from .models import Ticket
from .permissions import IsPremiumUser
from .serializers import TicketSerializer


class TicketListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/tickets/  -> list the logged-in user's booked tickets
    POST /api/tickets/  -> book a new ticket

    Requires: authenticated AND premium (IsPremiumUser).
    Non-premium (but logged in) users get 403 Forbidden.
    Anonymous users get 401/403 depending on client (no auth = blocked either way).
    """
    serializer_class = TicketSerializer

    # Accept either Token or Session auth so this can be tested easily
    # via curl (Token) or the browsable API (Session).
    authentication_classes = [TokenAuthentication, SessionAuthentication]
    permission_classes = [IsAuthenticated, IsPremiumUser]

    def get_queryset(self):
        return Ticket.objects.filter(user=self.request.user).order_by("-booked_at")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
