import requests
from django.conf import settings


# ------------------------------------------------------------------
# Task 2: Mailgun — welcome email on registration
# ------------------------------------------------------------------
def send_welcome_email(user):
    """
    Calls Mailgun's API directly via `requests` (as the task specifies)
    to send a welcome email when a new user registers.

    If MAILGUN_API_KEY / MAILGUN_DOMAIN aren't configured yet (e.g. while
    developing without real credentials), this runs in "demo mode" —
    it doesn't crash, it just returns a note saying what *would* have
    been sent. Once real keys are added to .env it sends for real.
    """
    if not settings.MAILGUN_API_KEY or not settings.MAILGUN_DOMAIN:
        return {
            "demo_mode": True,
            "message": f"[DEMO] Welcome email would be sent to {user.email} "
                       f"with body: 'Hi {user.username}, welcome aboard!'",
        }

    response = requests.post(
        f"https://api.mailgun.net/v3/{settings.MAILGUN_DOMAIN}/messages",
        auth=("api", settings.MAILGUN_API_KEY),
        data={
            "from": f"Welcome Bot <mailgun@{settings.MAILGUN_DOMAIN}>",
            "to": [user.email],
            "subject": "Welcome!",
            "text": f"Hi {user.username}, welcome aboard! We're glad you signed up.",
        },
        timeout=10,
    )
    return {
        "demo_mode": False,
        "status_code": response.status_code,
        "message": "Email sent via Mailgun" if response.ok else f"Mailgun error: {response.text}",
    }


# ------------------------------------------------------------------
# Task 3: Twilio — send OTP via SMS
# ------------------------------------------------------------------
def send_otp_sms(phone_number, code):
    """
    Sends the OTP via Twilio's SMS API.

    Same demo-mode fallback as above: without real Twilio credentials
    configured, it doesn't call the network or crash — it just reports
    what would have been sent so the rest of the flow (view, template,
    OTP model) can still be tested end-to-end.
    """
    if not settings.TWILIO_ACCOUNT_SID or not settings.TWILIO_AUTH_TOKEN:
        return {
            "demo_mode": True,
            "message": f"[DEMO] OTP {code} would be sent via SMS to {phone_number}",
        }

    from twilio.rest import Client  # imported here so the package is only required when actually used

    client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
    message = client.messages.create(
        body=f"Your OTP code is {code}. It expires in 5 minutes.",
        from_=settings.TWILIO_PHONE_NUMBER,
        to=phone_number,
    )
    return {
        "demo_mode": False,
        "sid": message.sid,
        "message": "OTP sent via Twilio",
    }
