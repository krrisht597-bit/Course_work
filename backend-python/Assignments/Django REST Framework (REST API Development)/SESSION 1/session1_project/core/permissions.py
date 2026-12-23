from rest_framework.permissions import BasePermission


class IsPremiumUser(BasePermission):
    """
    Task 4: Custom permission class.

    Only allows access to users who are:
      1. Authenticated, AND
      2. Have a related UserProfile with is_premium=True

    Used to protect /api/tickets/ for a BookMyShow-style ticket booking API,
    so only premium members can book tickets.
    """

    message = "Only premium users are allowed to access this resource. Upgrade your account to premium."

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        profile = getattr(user, "profile", None)
        return bool(profile and profile.is_premium)
