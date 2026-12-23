# Session 16 — Django Integrations

Google Login (social-auth-app-django) · Mailgun welcome email · Twilio OTP via SMS.
Covers all 4 tasks.

## Setup

```bash
pip install -r requirements.txt
python manage.py makemigrations core
python manage.py migrate
cp .env.example .env      # then fill in real API keys (optional, see below)
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Important: this project runs WITHOUT real API keys too

Google OAuth, Mailgun and Twilio all need real, paid/registered accounts and
credentials that only you can generate. So this project ships in **"demo
mode"**: if a service's keys aren't in `.env`, the code still runs the full
flow (registration, OTP generation, OTP verification, etc.) but instead of
actually calling the external API, it shows what *would* have been sent.
The moment you add real credentials to `.env`, the same code paths send
real requests — nothing else needs to change.

## Where each task lives

**Task 1 — Google Login**
- `pip install social-auth-app-django` is already in `requirements.txt`
- `integrations_hub/settings.py` → `AUTHENTICATION_BACKENDS`,
  `SOCIAL_AUTH_GOOGLE_OAUTH2_KEY` / `SECRET` (read from `.env`)
- `integrations_hub/urls.py` → `social-auth/` routes included
- `core/templates/core/home.html` → shows `user.first_name`, `user.last_name`,
  `user.email` once logged in
- **To go live:** create OAuth credentials at
  https://console.cloud.google.com/apis/credentials, set the authorized
  redirect URI to `http://127.0.0.1:8000/social-auth/complete/google-oauth2/`,
  and put the client ID/secret in `.env`

**Task 2 — Mailgun welcome email**
- `core/utils.py` → `send_welcome_email()` calls Mailgun's API directly with
  the `requests` library
- `core/views.py` → `register()` calls it right after `form.save()`
- **To go live:** get an API key + sandbox domain from https://app.mailgun.com/
  and put them in `.env`

**Task 3 — Twilio OTP via SMS**
- `core/utils.py` → `send_otp_sms()` uses the official `twilio` SDK
- `core/views.py` → `send_otp()` generates a 6-digit code and calls it,
  then shows the "OTP Sent!" confirmation page
- **To go live:** get Account SID, Auth Token and a Twilio phone number from
  https://console.twilio.com/ and put them in `.env`

**Task 4 — OTP storage & verification model**
- `core/models.py` → `OTP` model (phone number, code, timestamps, `is_verified`)
  — first drafted with AI assistance, then reviewed and adapted: added
  `expires_at` / `is_expired()` so codes can't be reused indefinitely, and
  `generate_code()` as a model-level helper
- `core/views.py` → `verify_otp()` checks the submitted code against the
  most recent unverified OTP for that phone number and marks it verified

## Quick test flow (no real credentials needed)

1. Go to `/register/` → create an account → you'll see a "demo mode" message
   showing the welcome email that *would* be sent
2. Go to `/send-otp/` → enter any phone number like `+919876543210` → you'll
   see a "demo mode" message with the OTP code, then enter that code on the
   confirmation page to verify it
3. Check `/admin/core/otp/` to see stored OTP records
