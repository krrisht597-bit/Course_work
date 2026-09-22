"""
Reusable Django email-sending functions.
"""

from django.conf import settings
from django.core.mail import send_mail, EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags


def send_plain_email(subject, message, recipient_list, from_email=None):
    """
    Simple plain-text email.

    Example:
        send_plain_email(
            subject="Test Subject",
            message="Hello, this is a plain text email.",
            recipient_list=["someone@example.com"],
        )
    """
    from_email = from_email or settings.DEFAULT_FROM_EMAIL
    return send_mail(
        subject=subject,
        message=message,
        from_email=from_email,
        recipient_list=recipient_list,
        fail_silently=False,
    )


def send_html_email(subject, template_name, context, recipient_list, from_email=None):
    """
    HTML email using a Django template, with automatic plain-text fallback.

    Example:
        send_html_email(
            subject="Welcome!",
            template_name="emails/welcome_email.html",
            context={"username": "Rahul"},
            recipient_list=["someone@example.com"],
        )
    """
    from_email = from_email or settings.DEFAULT_FROM_EMAIL

    html_content = render_to_string(template_name, context)
    text_content = strip_tags(html_content)  # fallback for clients that don't render HTML

    email = EmailMultiAlternatives(
        subject=subject,
        body=text_content,
        from_email=from_email,
        to=recipient_list,
    )
    email.attach_alternative(html_content, "text/html")
    return email.send(fail_silently=False)


def send_welcome_email(user):
    """
    Welcome email jo signup ke baad naye user ko jaata hai.
    `user` ek Django User instance honi chahiye (username, email attributes ke saath).
    """
    if not user.email:
        return  # email na ho to skip karo

    return send_html_email(
        subject="Welcome to Our Platform 🎉",
        template_name="emails/welcome_email.html",
        context={
            "username": user.get_username(),
            "site_name": "MyApp",
        },
        recipient_list=[user.email],
    )
