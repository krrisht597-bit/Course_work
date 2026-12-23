"""
Optional demo view: signup form jo naya User create karta hai.
User create hote hi signals.py automatically welcome email trigger kar dega.
"""

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

User = get_user_model()


class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True)  # welcome email isi par jayega

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "password1", "password2")


def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()  # -> post_save signal fire hoga -> welcome email jayega
            return redirect("signup_success")
    else:
        form = SignupForm()

    return render(request, "emails/signup_form.html", {"form": form})


def signup_success_view(request):
    return render(request, "emails/signup_success.html")
