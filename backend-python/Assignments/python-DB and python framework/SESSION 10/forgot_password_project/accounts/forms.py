from django import forms


class ForgotPasswordForm(forms.Form):
    """Task 1: Form where the user enters their email to request a
    password reset (OTP)."""

    email = forms.EmailField(
        label="Email address",
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "Enter your registered email",
        }),
    )


class OTPVerifyForm(forms.Form):
    """Task 3: Form where the user enters the OTP they received by email."""

    otp = forms.CharField(
        label="Enter OTP",
        max_length=6,
        min_length=6,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "6-digit OTP",
        }),
    )
