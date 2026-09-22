from django.core.management.base import BaseCommand
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = "Task 2: Use exclude() with __contains to get users who do NOT have 'gmail.com' in their email"

    def handle(self, *args, **options):
        # ------------------------------------------------------------
        # The actual ORM query for Task 2
        # __contains does a case-sensitive substring match;
        # exclude() flips it into a "does NOT contain" filter.
        # ------------------------------------------------------------
        non_gmail_users = User.objects.exclude(email__contains='gmail.com')

        self.stdout.write(self.style.SUCCESS(
            f"\nUsers whose email does NOT contain 'gmail.com'  (found {non_gmail_users.count()}):\n"
        ))
        for u in non_gmail_users:
            self.stdout.write(f"  - {u.username}  |  {u.email}")

        self.stdout.write(self.style.WARNING(
            "\nQuery used: User.objects.exclude(email__contains='gmail.com')"
        ))
