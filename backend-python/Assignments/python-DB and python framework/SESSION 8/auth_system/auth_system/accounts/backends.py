from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
from django.db.models import Q

User = get_user_model()


class EmailOrUsernameBackend(ModelBackend):
    """
    Custom authentication backend.

    Allows a user to log in with EITHER their username OR their email
    address, typed into the same "username" field on the login form.

    How it works:
    1. Try to find a User whose username OR email matches what was typed.
    2. If found, use Django's built-in `check_password()` which internally
       re-hashes the entered password with the same algorithm/salt used
       when the account was created, and compares the hashes
       (the raw password is NEVER stored or compared directly).
    3. Return the user only if the password is correct AND the account
       is allowed to log in (`user_can_authenticate` checks is_active).
    """

    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None or password is None:
            return None

        try:
            user = User.objects.get(
                Q(username__iexact=username) | Q(email__iexact=username)
            )
        except User.DoesNotExist:
            # Run the hasher anyway to avoid leaking (via timing) whether
            # the username/email exists in the database.
            User().set_password(password)
            return None
        except User.MultipleObjectsReturned:
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
