from django.urls import path
from . import views
from . import views_generic

urlpatterns = [
    # Task 3 & 4: plain APIView based CRUD
    path('restaurants/', views.RestaurantListCreateAPIView.as_view(), name='restaurant-list-create'),
    path('restaurants/<int:pk>/', views.RestaurantDetailAPIView.as_view(), name='restaurant-detail'),

    # Task 5: GenericAPIView + mixins based CRUD
    path('generic/restaurants/', views_generic.RestaurantListCreateGenericView.as_view(), name='restaurant-list-create-generic'),
    path('generic/restaurants/<int:pk>/', views_generic.RestaurantDetailGenericView.as_view(), name='restaurant-detail-generic'),
]
