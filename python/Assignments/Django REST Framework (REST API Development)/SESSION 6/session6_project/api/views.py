"""
Session 6 - Advanced Features + Deployment
All 5 tasks implemented as DRF views.
"""
import os
import uuid
import requests

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status


# ---------------------------------------------------------------------------
# TASK 1: /api/send-email/
# Sends a welcome email to a user using Mailgun's API when a POST request
# is made with the user's email address.
# ---------------------------------------------------------------------------
MAILGUN_API_KEY = os.environ.get("MAILGUN_API_KEY", "your-mailgun-api-key")
MAILGUN_DOMAIN = os.environ.get("MAILGUN_DOMAIN", "sandboxXXXXX.mailgun.org")


@api_view(["POST"])
@permission_classes([AllowAny])
def send_email(request):
    email = request.data.get("email")

    if not email:
        return Response(
            {"error": "Email field is required."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        response = requests.post(
            f"https://api.mailgun.net/v3/{MAILGUN_DOMAIN}/messages",
            auth=("api", MAILGUN_API_KEY),
            data={
                "from": f"Welcome Bot <mailgun@{MAILGUN_DOMAIN}>",
                "to": [email],
                "subject": "Welcome!",
                "text": "Thanks for signing up. We're glad to have you here!",
            },
            timeout=10,
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as exc:
        return Response(
            {"error": "Failed to send email.", "details": str(exc)},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    return Response(
        {"message": f"Welcome email sent to {email}.", "mailgun_response": response.json()},
        status=status.HTTP_200_OK,
    )


# ---------------------------------------------------------------------------
# TASK 2: /api/send-sms/
# Accepts a phone number and message, then sends the SMS using Twilio's API.
# ---------------------------------------------------------------------------
from twilio.rest import Client  # noqa: E402  (import kept near usage for clarity)

TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID", "your-twilio-account-sid")
TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN", "your-twilio-auth-token")
TWILIO_FROM_NUMBER = os.environ.get("TWILIO_FROM_NUMBER", "+15005550006")  # magic test number


@api_view(["POST"])
@permission_classes([AllowAny])
def send_sms(request):
    phone_number = request.data.get("phone_number")
    message = request.data.get("message")

    if not phone_number or not message:
        return Response(
            {"error": "Both 'phone_number' and 'message' fields are required."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        sms = client.messages.create(
            body=message,
            from_=TWILIO_FROM_NUMBER,
            to=phone_number,
        )
    except Exception as exc:  # twilio.base.exceptions.TwilioRestException etc.
        return Response(
            {"error": "Failed to send SMS.", "details": str(exc)},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    return Response(
        {
            "message": "SMS sent successfully.",
            "sid": sms.sid,
            "status": sms.status,
            "to": phone_number,
        },
        status=status.HTTP_200_OK,
    )


# ---------------------------------------------------------------------------
# TASK 3: /api/pay/
# Simulates a payment using Stripe's TEST API keys — accepts amount and
# currency, returns a custom JSON response with payment status + txn id.
# ---------------------------------------------------------------------------
import stripe  # noqa: E402

stripe.api_key = os.environ.get("STRIPE_SECRET_KEY", "sk_test_your_test_key_here")


@api_view(["POST"])
@permission_classes([AllowAny])
def pay(request):
    amount = request.data.get("amount")
    currency = request.data.get("currency", "usd")

    if amount is None:
        return Response(
            {"error": "'amount' field is required (in the smallest currency unit, e.g. cents)."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        amount = int(amount)
    except (TypeError, ValueError):
        return Response({"error": "'amount' must be an integer."}, status=status.HTTP_400_BAD_REQUEST)

    try:
        # Uses Stripe's built-in test token so no real card / real money is involved.
        intent = stripe.PaymentIntent.create(
            amount=amount,
            currency=currency,
            payment_method="pm_card_visa",  # Stripe test payment method
            confirm=True,
            automatic_payment_methods={"enabled": True, "allow_redirects": "never"},
        )
    except stripe.error.StripeError as exc:
        return Response(
            {
                "status": "failed",
                "transaction_id": None,
                "error": str(exc.user_message or exc),
            },
            status=status.HTTP_402_PAYMENT_REQUIRED,
        )

    return Response(
        {
            "status": intent.status,          # e.g. "succeeded"
            "transaction_id": intent.id,       # e.g. "pi_3P..."
            "amount": amount,
            "currency": currency,
        },
        status=status.HTTP_200_OK,
    )


# ---------------------------------------------------------------------------
# TASK 4: Google Login → JWT
# Users authenticate with a Google ID token (obtained client-side) and get
# back a JWT access/refresh pair for your API.
# Uses: google-auth (to verify the token) + djangorestframework-simplejwt
# (to issue your API's own JWTs). django-allauth / social-auth are the
# alternative "batteries-included" route mentioned in the hint.
# ---------------------------------------------------------------------------
from django.contrib.auth import get_user_model  # noqa: E402
from google.oauth2 import id_token as google_id_token  # noqa: E402
from google.auth.transport import requests as google_requests  # noqa: E402
from rest_framework_simplejwt.tokens import RefreshToken  # noqa: E402

GOOGLE_CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID", "your-google-oauth-client-id.apps.googleusercontent.com")

User = get_user_model()


@api_view(["POST"])
@permission_classes([AllowAny])
def google_login(request):
    token = request.data.get("id_token")

    if not token:
        return Response({"error": "'id_token' field is required."}, status=status.HTTP_400_BAD_REQUEST)

    try:
        idinfo = google_id_token.verify_oauth2_token(
            token, google_requests.Request(), GOOGLE_CLIENT_ID
        )
    except ValueError as exc:
        return Response(
            {"error": "Invalid Google token.", "details": str(exc)},
            status=status.HTTP_401_UNAUTHORIZED,
        )

    email = idinfo.get("email")
    name = idinfo.get("name", "")

    if not email:
        return Response({"error": "Google token did not contain an email."}, status=status.HTTP_400_BAD_REQUEST)

    user, _created = User.objects.get_or_create(
        username=email,
        defaults={"email": email, "first_name": name},
    )

    refresh = RefreshToken.for_user(user)

    return Response(
        {
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": {"email": user.email, "username": user.username},
        },
        status=status.HTTP_200_OK,
    )
