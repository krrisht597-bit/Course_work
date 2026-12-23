from django.contrib.auth import views as auth_views
from django.urls import path
from . import views
from .forms import StyledAuthenticationForm

urlpatterns = [
    path('', views.home, name='home'),
    path('categories/', views.categories, name='categories'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('search/', views.search, name='search'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),

    # Auth
    path('signup/', views.signup, name='signup'),
    path(
        'login/',
        auth_views.LoginView.as_view(template_name='login.html', authentication_form=StyledAuthenticationForm),
        name='login',
    ),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Checkout & Orders
    path('checkout/', views.checkout, name='checkout'),
    path('checkout/verify/', views.payment_verify, name='payment_verify'),
    path('checkout/failed/<int:order_id>/', views.payment_failed, name='payment_failed'),
    path('orders/', views.my_orders, name='my_orders'),
    path('orders/<int:order_id>/', views.order_detail, name='order_detail'),
]
