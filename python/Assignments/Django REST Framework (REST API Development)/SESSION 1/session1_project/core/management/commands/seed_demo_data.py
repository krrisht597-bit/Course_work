from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from rest_framework.authtoken.models import Token

from core.models import UserProfile


class Command(BaseCommand):
    help = "Creates demo users (regular + premium) with tokens, for testing the Session 4 assignment endpoints."

    def handle(self, *args, **options):
        users_to_create = [
            # username, password, is_premium, is_staff/superuser
            ("alice", "alicepass123", False),
            ("bob_premium", "bobpass123", True),
        ]

        for username, password, is_premium in users_to_create:
            user, created = User.objects.get_or_create(username=username)
            if created:
                user.set_password(password)
                user.save()
                self.stdout.write(self.style.SUCCESS(f"Created user '{username}'"))
            else:
                self.stdout.write(f"User '{username}' already exists")

            profile, _ = UserProfile.objects.get_or_create(user=user)
            profile.is_premium = is_premium
            profile.save()

            token, _ = Token.objects.get_or_create(user=user)

            self.stdout.write(
                self.style.NOTICE(
                    f"  username={username}  password={password}  "
                    f"is_premium={is_premium}  token={token.key}"
                )
            )

        self.stdout.write(self.style.SUCCESS("\nDemo data ready. Use these credentials to test each endpoint."))
