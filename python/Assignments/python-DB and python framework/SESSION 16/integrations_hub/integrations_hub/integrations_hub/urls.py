from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('social-auth/', include('social_django.urls', namespace='social')),  # Task 1: Google login routes
    path('', include('core.urls')),
]
