from django.conf import settings
from django.core.validators import RegexValidator
from django.db import models


# TASK 5: Constraint - phone number must be exactly 10 digits.
phone_validator = RegexValidator(
    regex=r'^\d{10}$',
    message='Enter a valid phone number. It must be exactly 10 digits (e.g. 9876543210).',
)


class InfluencerProfile(models.Model):
    """
    TASK 2: Django model to hold each user's public influencer profile.
    """

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='influencer_profile',
    )
    display_name = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)

    # TASK 2: profile pictures uploaded to MEDIA_ROOT/profile_pics/
    profile_pic = models.ImageField(
        upload_to='profile_pics/',
        blank=True,
        null=True,
    )

    # TASK 5: phone number, exactly 10 digits, validated.
    phone_number = models.CharField(
        max_length=10,
        blank=True,
        validators=[phone_validator],
        help_text='10-digit phone number, digits only.',
    )

    class Meta:
        verbose_name = 'Influencer Profile'
        verbose_name_plural = 'Influencer Profiles'

    def __str__(self):
        return self.display_name or self.user.username

    # TASK 4 helper: used by the template to decide whether to show the
    # uploaded picture or fall back to a default avatar.
    @property
    def has_profile_pic(self):
        return bool(self.profile_pic) and bool(self.profile_pic.name)
