"""
Signal: naye user ke signup hote hi welcome email bhejna.
"""

from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver

from .utils import send_welcome_email

User = get_user_model()  # default: auth.User, ya apka custom user model


@receiver(post_save, sender=User)
def welcome_email_on_signup(sender, instance, created, **kwargs):
    """
    Jab bhi User model me naya row create hota hai (signup),
    ye function automatically call hota hai aur welcome email bhejta hai.
    """
    if created:
        send_welcome_email(instance)
