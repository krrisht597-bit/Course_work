from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'form-control'})
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})


class PhoneForm(forms.Form):
    phone_number = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+919876543210'}),
        help_text="Include country code, e.g. +91 for India"
    )


class OTPVerifyForm(forms.Form):
    phone_number = forms.CharField(widget=forms.HiddenInput())
    code = forms.CharField(
        max_length=6, min_length=6,
        widget=forms.TextInput(attrs={'class': 'form-control text-center', 'placeholder': '6-digit code'})
    )
