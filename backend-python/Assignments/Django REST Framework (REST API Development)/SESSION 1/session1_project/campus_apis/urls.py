from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path("admin/", admin.site.urls),

    # Helper endpoint to generate a Token for a user (username + password -> token)
    # POST {"username": "...", "password": "..."} to /api/auth/token/
    path("api/auth/token/", obtain_auth_token, name="api_token_auth"),

    # Task 1: BasicAuthentication - music app playlists
    path("api/playlists/", include("core.urls_playlists")),

    # Task 2: TokenAuthentication - Zomato-style food ordering orders
    path("api/orders/", include("core.urls_orders")),

    # Task 3: SessionAuthentication - Flipkart-style cart
    path("api/cart/", include("core.urls_cart")),

    # Task 4: Custom IsPremiumUser permission - BookMyShow-style tickets
    path("api/tickets/", include("core.urls_tickets")),

    # Browsable API login/logout (needed so SessionAuthentication has a login page)
    path("api-auth/", include("rest_framework.urls")),
]
