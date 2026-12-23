from django.contrib import admin
from .models import Restaurant


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'cuisine', 'location']
    list_filter = ['cuisine']
    search_fields = ['name', 'cuisine', 'location']
