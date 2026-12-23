from django.shortcuts import redirect
from django.urls import resolve, reverse, Resolver404


class BlockExpiredOTPAccessMiddleware:
    """
    Task 5:
    Custom middleware that checks if the OTP session key is missing or
    expired whenever a user tries to access the OTP verification page.
    If the OTP session key is not present (never requested, already
    verified, or expired after 5 minutes), the user is redirected back
    to the forgot password form so they can request a new OTP.
    """

    # Path name(s) that require a valid OTP session to be accessed.
    PROTECTED_URL_NAMES = ["verify_otp"]

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # request.resolver_match is not yet populated at this point in the
        # middleware chain (it gets set once the URL resolver dispatches to
        # the view), so we resolve the current path ourselves to find out
        # which URL name is being requested.
        try:
            url_name = resolve(request.path_info).url_name
        except Resolver404:
            url_name = None

        if url_name in self.PROTECTED_URL_NAMES:
            # Django automatically removes/expires session keys once their
            # expiry time has passed, so a missing 'otp' key covers both
            # "never requested an OTP" and "the OTP session already expired".
            if "otp" not in request.session:
                return redirect(reverse("forgot_password"))

        return self.get_response(request)
