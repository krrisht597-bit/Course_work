from django.contrib import admin
from .models import OTP


@admin.register(OTP)
class OTPAdmin(admin.ModelAdmin):
    list_display = ('phone_number', 'code', 'is_verified', 'created_at', 'expires_at')
    list_filter = ('is_verified',)
