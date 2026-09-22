import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'orm_deep_dive.settings')

application = get_asgi_application()
