from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CategoryListAPIView,
    MenuItemListCreateAPIView, MenuItemDetailAPIView,
    OrderViewSet,
    CategoryViewSet, MenuItemViewSet,
    MyOrdersAPIView,
)

# Section C capstone router: full CRUD for all 3 resources via ModelViewSet
router = DefaultRouter()
router.register(r'v2/categories', CategoryViewSet, basename='v2-category')
router.register(r'v2/menu-items', MenuItemViewSet, basename='v2-menuitem')
router.register(r'orders', OrderViewSet, basename='order')  # Task 3

urlpatterns = [
    # Task 1
    path('categories/', CategoryListAPIView.as_view(), name='category-list'),

    # Task 2
    path('menu-items/', MenuItemListCreateAPIView.as_view(), name='menuitem-list-create'),
    path('menu-items/<int:pk>/', MenuItemDetailAPIView.as_view(), name='menuitem-detail'),

    # Task 4
    path('my-orders/', MyOrdersAPIView.as_view(), name='my-orders'),

    # Task 3 + Section C (router-generated URLs)
    path('', include(router.urls)),
]
