import random

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import ForgotPasswordForm, OTPVerifyForm

# How long (in seconds) the OTP session should stay valid.
# Task 4 asks for a 5 minute expiry -> 5 * 60 = 300 seconds.
OTP_SESSION_EXPIRY_SECONDS = 300


def forgot_password_view(request):
    """
    Task 1 & 2:
    Renders a form where the user enters their email to request a password
    reset. On submit, generates a random 6-digit OTP, stores it in the
    session (request.session['otp']) together with the email, sends it to
    the user's email using Django's send_mail(), and sets the session to
    expire after 5 minutes (Task 4).
    """
    form = ForgotPasswordForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        email = form.cleaned_data["email"]

        # Generate a random 6-digit OTP, e.g. 048213
        otp = f"{random.randint(0, 999999):06d}"

        # Store the OTP (and the related email) in the session.
        request.session["otp"] = otp
        request.session["otp_email"] = email

        # Task 4: the OTP should become invalid after 5 minutes.
        # This must be called AFTER the session values are set, so the
        # expiry applies to this session.
        request.session.set_expiry(OTP_SESSION_EXPIRY_SECONDS)

        # Task 2: email the OTP to the user using Django's send_mail.
        send_mail(
            subject="Your password reset OTP",
            message=(
                f"Your One-Time Password (OTP) is: {otp}\n\n"
                "This OTP is valid for 5 minutes. If you did not request "
                "a password reset, you can safely ignore this email."
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )

        messages.success(
            request,
            "An OTP has been sent to your email address. It is valid for 5 minutes.",
        )
        return redirect("verify_otp")

    return render(request, "accounts/forgot_password.html", {"form": form})


def verify_otp_view(request):
    """
    Task 3:
    Renders a form where the user enters the OTP they received by email,
    validates it against the value stored in the session, and shows a
    success or error message accordingly.
    """
    form = OTPVerifyForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        entered_otp = form.cleaned_data["otp"]
        session_otp = request.session.get("otp")

        if session_otp and entered_otp == session_otp:
            messages.success(request, "OTP verified successfully! You can now reset your password.")

            # OTP has served its purpose -> remove it so it can't be reused.
            del request.session["otp"]
            request.session.pop("otp_email", None)

            return redirect("reset_password_success")
        else:
            messages.error(request, "Invalid or expired OTP. Please try again.")

    return render(request, "accounts/verify_otp.html", {"form": form})


def reset_password_success_view(request):
    """A simple confirmation page shown after a successful OTP verification."""
    return render(request, "accounts/reset_password_success.html")
