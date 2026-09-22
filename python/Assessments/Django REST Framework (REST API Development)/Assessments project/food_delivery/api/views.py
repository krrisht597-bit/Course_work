from rest_framework import generics, status, viewsets, filters
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.pagination import PageNumberPagination

from .models import Category, MenuItem, Order
from .serializers import CategorySerializer, MenuItemSerializer, OrderSerializer
from .permissions import IsOwner


# =========================================================================
# TASK 1: Food Category Listing API  ->  GET /api/categories/
# Simple read-only endpoint built with ListAPIView.
# =========================================================================
class CategoryListAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


# =========================================================================
# TASK 2: Menu Item CRUD API  ->  /api/menu-items/  and /api/menu-items/<id>/
# Built with plain APIView (not a ViewSet) as required by Task 2, with
# explicit status codes: 201 create, 400 validation error, 404 not found.
# =========================================================================
class MenuItemListCreateAPIView(APIView):
    def get(self, request):
        items = MenuItem.objects.all()
        serializer = MenuItemSerializer(items, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = MenuItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MenuItemDetailAPIView(APIView):
    def get_object(self, pk):
        try:
            return MenuItem.objects.get(pk=pk)
        except MenuItem.DoesNotExist:
            return None

    def get(self, request, pk):
        item = self.get_object(pk)
        if item is None:
            return Response({"detail": "Menu item not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(MenuItemSerializer(item).data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        item = self.get_object(pk)
        if item is None:
            return Response({"detail": "Menu item not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = MenuItemSerializer(item, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        item = self.get_object(pk)
        if item is None:
            return Response({"detail": "Menu item not found."}, status=status.HTTP_404_NOT_FOUND)
        item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# =========================================================================
# TASK 3: Order Listing with ViewSets, Router and Pagination
# ModelViewSet auto-generates list/create/retrieve/update/partial_update/destroy.
# Registered with a DefaultRouter in urls.py under /api/orders/.
# Supports ?status=pending filtering via get_queryset(), and pagination
# (PAGE_SIZE=5) via the global DEFAULT_PAGINATION_CLASS in settings.py.
# =========================================================================
class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Order.objects.all().order_by('-created_at')
        status_param = self.request.query_params.get('status')
        if status_param:
            queryset = queryset.filter(status=status_param)
        return queryset

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


# =========================================================================
# Section C capstone: full CRUD ViewSets for Category and MenuItem too,
# so all three resources (Category, MenuItem, Order) go through
# ModelViewSet + DefaultRouter as required by the capstone.
# =========================================================================
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]


class MenuItemViewSet(viewsets.ModelViewSet):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'category__name']


# =========================================================================
# TASK 4: Token-Authenticated Order Placement
# POST /api/my-orders/  -> place an order as the logged-in user
# GET  /api/my-orders/  -> list only the logged-in user's own orders
# Unauthenticated requests -> HTTP 401 (TokenAuthentication supplies the
# WWW-Authenticate header, so IsAuthenticated returns 401, not 403).
# =========================================================================
class MyOrdersAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        orders = Order.objects.filter(owner=request.user).order_by('-created_at')
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = OrderSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(owner=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
