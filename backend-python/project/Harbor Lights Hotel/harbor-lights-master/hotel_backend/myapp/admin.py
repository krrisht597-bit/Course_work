from django.contrib import admin

from .models import Room, Booking, Food, Order, OrderItem

admin.site.register(Room)
admin.site.register(Booking)
admin.site.register(Food)
admin.site.register(Order)
admin.site.register(OrderItem)
