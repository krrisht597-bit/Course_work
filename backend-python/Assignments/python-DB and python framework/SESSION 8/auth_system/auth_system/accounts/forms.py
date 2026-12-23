from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User


class RegisterForm(UserCreationForm):
    """
    Sign-up form.

    Built on top of Django's UserCreationForm, which already:
    - validates that the two password fields match
    - runs AUTH_PASSWORD_VALIDATORS (min length, not too common, etc.)
    - hashes the password with `set_password()` inside save() -- the
      plain-text password is never written to the database.
    """
    email = forms.EmailField(required=True, help_text="Required. A valid email address.")

    class Meta:
        model = User
        fields = ("username", "email", "first_name", "last_name", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("A user with that email already exists.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user


class LoginForm(AuthenticationForm):
    """
    Login form. Reuses Django's AuthenticationForm, just relabels the
    'username' field so it's clear you can type a username OR an email
    (our custom EmailOrUsernameBackend handles the actual lookup).
    """
    username = forms.CharField(label="Username or Email")
