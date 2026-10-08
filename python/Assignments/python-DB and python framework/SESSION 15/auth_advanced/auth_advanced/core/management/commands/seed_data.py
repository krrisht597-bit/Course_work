from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from core.models import Order, Product, Movie, Review, Playlist


class Command(BaseCommand):
    help = "Sets up groups/permissions (Tasks 2, 3, 5) and seeds demo users + data for all 5 tasks"

    def handle(self, *args, **options):
        # ------------------------------------------------------------
        # Reset (keep it idempotent / safe to re-run)
        # ------------------------------------------------------------
        User.objects.filter(is_superuser=False).delete()
        Review.objects.all().delete()
        Movie.objects.all().delete()
        Product.objects.all().delete()
        Order.objects.all().delete()
        Playlist.objects.all().delete()
        for name in ['Seller', 'Buyer', 'MovieCritic', 'MovieFan', 'Admin']:
            Group.objects.filter(name=name).delete()

        # ------------------------------------------------------------
        # Task 2: Seller / Buyer groups + custom permission
        # ------------------------------------------------------------
        seller_group, _ = Group.objects.get_or_create(name='Seller')
        buyer_group, _ = Group.objects.get_or_create(name='Buyer')

        can_post_product = Permission.objects.get(
            codename='can_post_product',
            content_type=ContentType.objects.get_for_model(Product),
        )
        seller_group.permissions.add(can_post_product)
        self.stdout.write(self.style.SUCCESS(
            "Created 'Seller' & 'Buyer' groups; granted 'can_post_product' to Seller"
        ))

        # ------------------------------------------------------------
        # Task 3: MovieCritic (add + change + view) / MovieFan (view only)
        # ------------------------------------------------------------
        critic_group, _ = Group.objects.get_or_create(name='MovieCritic')
        fan_group, _ = Group.objects.get_or_create(name='MovieFan')

        review_ct = ContentType.objects.get_for_model(Review)
        add_review = Permission.objects.get(codename='add_review', content_type=review_ct)
        change_review = Permission.objects.get(codename='change_review', content_type=review_ct)
        view_review = Permission.objects.get(codename='view_review', content_type=review_ct)

        critic_group.permissions.add(add_review, change_review, view_review)
        fan_group.permissions.add(view_review)
        self.stdout.write(self.style.SUCCESS(
            "Created 'MovieCritic' (add/change/view) & 'MovieFan' (view only) groups on Review"
        ))

        # ------------------------------------------------------------
        # Task 5: Admin group — full control over Playlist
        # (enforced both via these permissions AND via the has_*_permission
        # overrides in PlaylistAdmin, so it's airtight)
        # ------------------------------------------------------------
        admin_group, _ = Group.objects.get_or_create(name='Admin')
        playlist_ct = ContentType.objects.get_for_model(Playlist)
        playlist_perms = Permission.objects.filter(content_type=playlist_ct)
        admin_group.permissions.add(*playlist_perms)
        self.stdout.write(self.style.SUCCESS("Created 'Admin' group with full Playlist permissions"))

        # ------------------------------------------------------------
        # Demo users (password for all: testpass123)
        # ------------------------------------------------------------
        seller = User.objects.create_user('seller_raj', 'raj@example.com', 'testpass123', is_staff=True)
        seller.groups.add(seller_group)

        buyer = User.objects.create_user('buyer_amit', 'amit@example.com', 'testpass123')
        buyer.groups.add(buyer_group)

        critic = User.objects.create_user('critic_neha', 'neha@example.com', 'testpass123', is_staff=True)
        critic.groups.add(critic_group)

        fan = User.objects.create_user('fan_priya', 'priya@example.com', 'testpass123', is_staff=True)
        fan.groups.add(fan_group)

        admin_user = User.objects.create_user('admin_vikram', 'vikram@example.com', 'testpass123', is_staff=True)
        admin_user.groups.add(admin_group)

        if not User.objects.filter(username='superadmin').exists():
            User.objects.create_superuser('superadmin', 'super@example.com', 'testpass123')

        self.stdout.write(self.style.SUCCESS(
            "Created demo users: seller_raj, buyer_amit, critic_neha, fan_priya, admin_vikram, superadmin"
        ))

        # ------------------------------------------------------------
        # Sample data
        # ------------------------------------------------------------
        Order.objects.create(user=buyer, item_name="Wireless Earbuds", status="Delivered")
        Order.objects.create(user=buyer, item_name="Running Shoes", status="Shipped")
        Order.objects.create(user=buyer, item_name="Coffee Mug", status="Delivered")

        Product.objects.create(name="Bluetooth Speaker", price=1499, seller=seller)
        Product.objects.create(name="Laptop Stand", price=899, seller=seller)

        movie = Movie.objects.create(title="12th Fail")
        Review.objects.create(movie=movie, reviewer=critic, comment="A must-watch, brilliantly acted.", rating=5)

        Playlist.objects.create(name="Late Night Lofi", owner=admin_user, song_count=24)
        Playlist.objects.create(name="Workout Mix", owner=admin_user, song_count=18)

        self.stdout.write(self.style.SUCCESS("\nAll groups, permissions, users and sample data are set up!"))
        self.stdout.write(self.style.WARNING("Login at /login/ with any demo username above, password: testpass123"))
