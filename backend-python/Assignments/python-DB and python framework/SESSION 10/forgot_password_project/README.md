# Session 10 — Forgot Password + Session Management (Django)

This project implements all 5 tasks:

1. **`forgot_password_view`** (`accounts/views.py`) — renders a form (email
   input) so the user can request a password reset.
2. On submit, a random **6-digit OTP** is generated, stored in
   `request.session['otp']`, and sent to the user's email using Django's
   **`send_mail()`**. The email backend is set to the **console backend**
   in `config/settings.py` (for testing — the "email" prints straight to
   your terminal instead of actually being sent).
3. **`verify_otp_view`** renders a form to enter the OTP, compares it to
   `request.session['otp']`, and shows a success or error message.
4. **Session expiry**: right after the OTP is stored,
   `request.session.set_expiry(300)` is called, so the OTP session becomes
   invalid after **5 minutes**.
5. **`accounts/middleware.py`** contains `BlockExpiredOTPAccessMiddleware`,
   which checks — on every request to the OTP verification page — whether
   `'otp'` is present in the session. If it's missing (never requested, or
   expired), the user is redirected back to the forgot password form.

## Project structure

```
config/            Django project settings/urls
accounts/
    views.py        forgot_password_view, verify_otp_view
    forms.py        ForgotPasswordForm, OTPVerifyForm
    middleware.py    BlockExpiredOTPAccessMiddleware
    urls.py
    templates/accounts/  HTML templates
manage.py
```

## How to run it

1. Install Django (only dependency):
   ```
   pip install django
   ```

2. Run migrations (creates the sqlite DB used for sessions):
   ```
   python manage.py migrate
   ```

3. Start the dev server:
   ```
   python manage.py runserver
   ```

4. Open **http://127.0.0.1:8000/forgot-password/** in your browser.
   - Enter any email address and submit.
   - Look at your **terminal** — the OTP email (with the 6-digit code)
     will be printed there (console email backend).
   - Go to **http://127.0.0.1:8000/verify-otp/**, enter the code from
     the terminal, and submit.
   - Wait 5+ minutes (or clear cookies) and try `/verify-otp/` again —
     the middleware will redirect you back to `/forgot-password/` because
     the OTP session has expired.

## Sending real emails

By default `EMAIL_BACKEND` in `config/settings.py` is the console backend
(for testing, as the assignment hint suggests). To send real emails,
switch to the SMTP backend — see the commented example in
`config/settings.py`.
