
from django.apps import AppConfig


class TransportConfig(AppConfig):
    default_auto_field = "django_mongodb_backend.fields.ObjectIdAutoField"
    name = "transport"
    verbose_name = "TransitOps"
