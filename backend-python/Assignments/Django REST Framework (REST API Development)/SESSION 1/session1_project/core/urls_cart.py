from django.urls import path

from .views_cart import CartListCreateView

urlpatterns = [
    path("", CartListCreateView.as_view(), name="cart-list-create"),
]
