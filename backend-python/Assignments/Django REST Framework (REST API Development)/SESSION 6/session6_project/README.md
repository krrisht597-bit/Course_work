# Session 6 — Advanced Features + Deployment

Sabhi 4 coding tasks yahan implement kiye gaye hain. Task 5 (live deploy + screenshot)
aapko khud PythonAnywhere account par karna hoga — steps neeche diye hain.

## Files
- `api/views.py` — 4 endpoints: send-email, send-sms, pay, google-login
- `api/urls.py` — routes (`/api/send-email/`, `/api/send-sms/`, `/api/pay/`, `/api/auth/google/`)
- `settings_additions.py` — settings.py mein add/merge karne wali cheezein
- `requirements.txt` — dependencies

## Setup (local)

```bash
pip install -r requirements.txt
```

`settings.py` mein `api/urls.py` include karo aur `settings_additions.py` ki
values merge karo. Secrets ko environment variables se lo, code mein hardcode mat karo:

```bash
export MAILGUN_API_KEY="key-xxxxx"
export MAILGUN_DOMAIN="sandboxXXXX.mailgun.org"
export TWILIO_ACCOUNT_SID="ACxxxxx"
export TWILIO_AUTH_TOKEN="xxxxx"
export TWILIO_FROM_NUMBER="+15005550006"
export STRIPE_SECRET_KEY="sk_test_xxxxx"
export GOOGLE_CLIENT_ID="xxxxx.apps.googleusercontent.com"
```

Free/test credentials kahan se milenge:
- **Mailgun**: signup par free sandbox domain milta hai, sirf verified recipients ko email bhej sakte ho.
- **Twilio**: free trial account, trial number + verified "to" number use karo.
- **Stripe**: Dashboard → Developers → API keys → **Test mode** key (`sk_test_...`), koi real card charge nahi hota.
- **Google**: Google Cloud Console → Credentials → OAuth 2.0 Client ID.

## Testing with Postman

### 1. Send Email
`POST /api/send-email/`
```json
{ "email": "test@example.com" }
```

### 2. Send SMS
`POST /api/send-sms/`
```json
{ "phone_number": "+919876543210", "message": "Hello from Twilio!" }
```

### 3. Payment
`POST /api/pay/`
```json
{ "amount": 5000, "currency": "usd" }
```
Response:
```json
{ "status": "succeeded", "transaction_id": "pi_3P...", "amount": 5000, "currency": "usd" }
```

### 4. Google Login
Frontend se Google Sign-In se ek `id_token` milta hai (Google Identity Services JS library se).
`POST /api/auth/google/`
```json
{ "id_token": "<google-id-token-from-frontend>" }
```
Response mein aapke API ka apna JWT `access` + `refresh` token milega.

## Task 5 — Deploy to PythonAnywhere (aapko karna hai)

1. [pythonanywhere.com](https://www.pythonanywhere.com) par free account banao.
2. **Files/Bash console** khol kar apna project GitHub se clone karo (ya manually upload karo).
3. Bash console mein virtualenv banao aur `pip install -r requirements.txt` chalao.
4. **Web** tab → **Add a new web app** → Manual configuration → apna Python version choose karo.
5. WSGI configuration file edit karo — `os.environ` ke through apne secrets set karo, aur
   `DJANGO_SETTINGS_MODULE` sahi point karo.
6. **Web** tab mein "Virtualenv" path aur "Source code" path set karo, phir **Reload** button dabao.
7. Aapka app ab live hoga: `https://<yourusername>.pythonanywhere.com/api/send-email/`
8. Postman kholo, isi live URL par POST request bhejo (jaisa upar diya hai), aur
   response ka **screenshot lo** — yehi submission mein attach karna hai.

Agar deploy karte waqt koi specific error aaye (import error, static files, allowed hosts, etc.),
wo error message mujhe bhejo — main uska fix bata dunga.
