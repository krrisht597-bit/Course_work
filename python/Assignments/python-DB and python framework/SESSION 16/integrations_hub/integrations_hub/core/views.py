from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.utils import timezone
from .forms import RegisterForm, PhoneForm, OTPVerifyForm
from .models import OTP
from .utils import send_welcome_email, send_otp_sms


# ------------------------------------------------------------------
# Task 1: Homepage — shows the logged-in user's name & email after
# Google login (via social-auth-app-django). Also works for users
# who registered the normal way (Task 2).
# ------------------------------------------------------------------
def home(request):
    return render(request, 'core/home.html')


# ------------------------------------------------------------------
# Task 2: Registration — on success, send a Mailgun welcome email
# ------------------------------------------------------------------
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Multiple AUTHENTICATION_BACKENDS are configured (Google OAuth2 +
            # Django's default), so we must tell login() which one this user
            # just authenticated through.
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')

            result = send_welcome_email(user)
            if result.get('demo_mode'):
                messages.info(request, result['message'])
            else:
                messages.success(request, result['message'])

            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'core/register.html', {'form': form})


# ------------------------------------------------------------------
# Task 3: Send OTP via Twilio SMS, show "OTP sent" confirmation
# Task 4: OTP is stored via the OTP model and verified below
# ------------------------------------------------------------------
def send_otp(request):
    if request.method == 'POST':
        form = PhoneForm(request.POST)
        if form.is_valid():
            phone_number = form.cleaned_data['phone_number']
            code = OTP.generate_code()
            OTP.objects.create(phone_number=phone_number, code=code)

            result = send_otp_sms(phone_number, code)
            if result.get('demo_mode'):
                messages.info(request, result['message'])
            else:
                messages.success(request, result['message'])

            verify_form = OTPVerifyForm(initial={'phone_number': phone_number})
            return render(request, 'core/otp_sent.html', {
                'phone_number': phone_number,
                'verify_form': verify_form,
            })
    else:
        form = PhoneForm()
    return render(request, 'core/send_otp.html', {'form': form})


def verify_otp(request):
    if request.method == 'POST':
        form = OTPVerifyForm(request.POST)
        if form.is_valid():
            phone_number = form.cleaned_data['phone_number']
            code = form.cleaned_data['code']

            otp = OTP.objects.filter(
                phone_number=phone_number, code=code, is_verified=False
            ).order_by('-created_at').first()

            if otp is None:
                messages.error(request, "Invalid OTP code.")
            elif otp.is_expired():
                messages.error(request, "This OTP has expired. Please request a new one.")
            else:
                otp.is_verified = True
                otp.save()
                messages.success(request, f"Phone number {phone_number} verified successfully!")
                return redirect('home')

    return redirect('send_otp')
