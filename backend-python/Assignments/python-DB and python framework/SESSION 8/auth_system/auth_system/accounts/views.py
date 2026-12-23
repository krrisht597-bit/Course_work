from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect

from .forms import RegisterForm, LoginForm


def register_view(request):
    """
    Handles user sign-up.
    On success: creates the user (password hashed automatically via
    UserCreationForm/set_password), logs them straight in, and sends
    them to the home page.
    """
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user, backend="accounts.backends.EmailOrUsernameBackend")
            messages.success(request, f"Welcome, {user.username}! Your account was created.")
            return redirect("home")
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    """
    Handles user login using our custom LoginForm, which is validated
    against AUTHENTICATION_BACKENDS (username OR email + hashed password
    check happens inside EmailOrUsernameBackend.authenticate()).
    """
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            next_url = request.POST.get("next") or request.GET.get("next")
            return redirect(next_url or "home")
        else:
            messages.error(request, "Invalid username/email or password.")
    else:
        form = LoginForm(request)

    return render(request, "accounts/login.html", {"form": form})


@login_required
def logout_view(request):
    """Logs the current user out and redirects to the login page."""
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("login")


@login_required
def home_view(request):
    """Simple protected home page that shows the logged-in username."""
    return render(request, "accounts/home.html")
