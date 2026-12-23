import random
from django.db import models
from django.utils import timezone
from datetime import timedelta


class OTP(models.Model):
    """
    Stores a 6-digit OTP sent to a phone number via SMS (Task 3 & 4).
    Generated with the help of an AI draft, then reviewed and adapted:
    - added `expires_at` + `is_expired()` so codes can't be reused forever
    - added `is_verified` so a code can only be used once
    - added `generate_code()` as a model-level helper instead of leaving
      OTP generation scattered across views
    """
    phone_number = models.CharField(max_length=15)
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_verified = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(minutes=5)
        super().save(*args, **kwargs)

    def is_expired(self):
        return timezone.now() > self.expires_at

    @staticmethod
    def generate_code():
        return str(random.randint(100000, 999999))  # always 6 digits

    def __str__(self):
        return f"{self.phone_number} - {self.code} ({'verified' if self.is_verified else 'pending'})"
