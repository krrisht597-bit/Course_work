from django.urls import path

from myapp.views import (
    RoomAPI,
    RoomById,
    RoomCustomerInfoAPI, 


    BookingAPI,
    BookingById,
    BookingCancelAPI,
    AdminBookingAPI,
    AdminBookingByIdAPI,
    
    FoodAPI,
    FoodById,

    OrderAPI,
    OrderByIdAPI,
    AdminOrderAPI,

    RegisterAPI,
    LoginAPI,
)


urlpatterns = [

    # Rooms
    path(
        'rooms/',
        RoomAPI.as_view()
    ),

    path(
        'rooms/<str:id>/',
        RoomById.as_view()
    ),

    path(
    'room-customer-info/',
    RoomCustomerInfoAPI.as_view(),
    name='room-customer-info'
    ),

    # Bookings
    path(
        'bookings/',
        BookingAPI.as_view()
    ),

    path(
        'bookings/<str:id>/',
        BookingById.as_view()
    ),

    path(
        'bookings/<str:id>/cancel/',
        BookingCancelAPI.as_view()
    ),


    # Admin Bookings
    path(
        'admin/bookings/',
        AdminBookingAPI.as_view()
    ),

    path(
        'admin/bookings/<str:id>/',
        AdminBookingByIdAPI.as_view()
    ),


    # Food
    path(
        'foods/',
        FoodAPI.as_view()
    ),

    path(
        'foods/<str:id>/',
        FoodById.as_view()
    ),


    # Orders
    path(
        'orders/',
        OrderAPI.as_view()
    ),

    path(
        'orders/<str:id>/',
        OrderByIdAPI.as_view()
    ),


    # Admin Orders
    path(
        'admin/orders/',
        AdminOrderAPI.as_view()
    ),


    # Authentication
    path(
        'register/',
        RegisterAPI.as_view()
    ),

    path(
        'login/',
        LoginAPI.as_view()
    ),
]