from django.urls import path
from . import views

urlpatterns = [
    # Task 1
    path('music-weather/<str:city>/', views.music_weather, name='music-weather'),
    # Task 2
    path('food-location/', views.food_location, name='food-location'),
    # Task 3
    path('country-info/<str:country_name>/', views.country_info, name='country-info'),
    # Task 4
    path('github-repos/<str:username>/', views.github_repos, name='github-repos'),
]
