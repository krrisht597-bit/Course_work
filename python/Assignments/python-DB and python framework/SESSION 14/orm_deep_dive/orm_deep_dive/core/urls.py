from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('restaurants/', views.restaurants_view, name='restaurants'),
    path('movies/', views.movies_view, name='movies'),
    path('products/', views.products_paginated_view, name='products_paginated'),
]
