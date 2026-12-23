from django.urls import path
from . import views

urlpatterns = [
    path("send-email/", views.send_email, name="send-email"),
    path("send-sms/", views.send_sms, name="send-sms"),
    path("pay/", views.pay, name="pay"),
    path("auth/google/", views.google_login, name="google-login"),
]

# In your project-level urls.py, include this with a prefix, e.g.:
#
# from django.urls import path, include
# urlpatterns = [
#     path("api/", include("api.urls")),
# ]
#
# This gives you the exact routes required by the assignment:
#   POST /api/send-email/
#   POST /api/send-sms/
#   POST /api/pay/
#   POST /api/auth/google/
