from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.RoleAwareLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),

    path('orders/', views.my_orders, name='my_orders'),
    path('post-product/', views.post_product, name='post_product'),
    path('no-permission/', views.no_permission, name='no_permission'),

    path('dashboard/', views.dashboard_redirect, name='dashboard'),
    path('dashboard/seller/', views.seller_dashboard, name='seller_dashboard'),
    path('dashboard/buyer/', views.buyer_dashboard, name='buyer_dashboard'),
]
