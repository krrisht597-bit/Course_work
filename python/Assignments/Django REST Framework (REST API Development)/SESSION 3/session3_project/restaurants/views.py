from rest_framework import viewsets
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.filters import OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import Restaurant
from .serializers import RestaurantSerializer


# --- Task 2: PageNumberPagination (kept here for reference/switching) ---
# from rest_framework.pagination import PageNumberPagination
# class RestaurantPageNumberPagination(PageNumberPagination):
#     page_size = 3


class RestaurantViewSet(viewsets.ModelViewSet):
    """
    CRUD + pagination + ordering + filtering for Restaurant.

    Task 1: ModelViewSet registered with DefaultRouter (see config/urls.py)
    Task 2: PageNumberPagination -> /api/restaurants/?page=2
            (see RestaurantPageNumberPagination above; swap pagination_class
            to use it instead of LimitOffsetPagination)
    Task 3: LimitOffsetPagination -> /api/restaurants/?limit=2&offset=2
    Task 4: Ordering -> /api/restaurants/?ordering=name or ?ordering=-cuisine
    Task 5: Filtering -> /api/restaurants/?cuisine=Italian
    """
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer

    pagination_class = LimitOffsetPagination  # Task 3 (default active)
    # pagination_class = RestaurantPageNumberPagination  # Task 2 alternative

    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['cuisine']            # Task 5
    ordering_fields = ['name', 'cuisine']     # Task 4
