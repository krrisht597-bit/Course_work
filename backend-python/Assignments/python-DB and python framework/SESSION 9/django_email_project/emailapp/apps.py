from django.apps import AppConfig


class EmailappConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "emailapp"

    def ready(self):
        # Signals ko yaha import karna zaroori hai taaki
        # post_save receiver register ho jaaye app load hote hi.
        import emailapp.signals  # noqa: F401
