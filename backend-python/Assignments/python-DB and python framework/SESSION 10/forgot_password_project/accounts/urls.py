from django.urls import path

from . import views

urlpatterns = [
    path("forgot-password/", views.forgot_password_view, name="forgot_password"),
    path("verify-otp/", views.verify_otp_view, name="verify_otp"),
    path("reset-success/", views.reset_password_success_view, name="reset_password_success"),
]
