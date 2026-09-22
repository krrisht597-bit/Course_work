from rest_framework import generics, mixins

from .models import Restaurant
from .serializers import RestaurantSerializer


# ---------------------------------------------------------------------------
# Task 5: Refactored CRUD using GenericAPIView + mixins
# (much less boilerplate than the plain APIView version in views.py)
# ---------------------------------------------------------------------------

class RestaurantListCreateGenericView(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    generics.GenericAPIView,
):
    """
    GET  /api/generic/restaurants/   -> list all restaurants
    POST /api/generic/restaurants/   -> add a new restaurant
    """
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)


class RestaurantDetailGenericView(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    generics.GenericAPIView,
):
    """
    GET    /api/generic/restaurants/<id>/  -> retrieve a single restaurant
    PUT    /api/generic/restaurants/<id>/  -> full update by id
    PATCH  /api/generic/restaurants/<id>/  -> partial update by id
    DELETE /api/generic/restaurants/<id>/  -> remove by id
    """
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)
