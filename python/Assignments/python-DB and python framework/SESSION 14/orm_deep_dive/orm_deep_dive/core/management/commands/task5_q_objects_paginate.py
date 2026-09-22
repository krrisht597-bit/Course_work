from django.core.management.base import BaseCommand
from django.db.models import Q
from django.core.paginator import Paginator
from core.models import Product


class Command(BaseCommand):
    help = "Task 5: Use Q() to filter Electronics OR price < 1000, then paginate 5 per page"

    def add_arguments(self, parser):
        parser.add_argument('--page', type=int, default=1, help="Page number to display")

    def handle(self, *args, **options):
        # ------------------------------------------------------------
        # The actual ORM query for Task 5
        # Q() objects let us combine conditions with OR (the | operator).
        # A plain filter(category__name='Electronics', price__lt=1000)
        # would mean AND — we need OR, hence Q().
        # ------------------------------------------------------------
        products = Product.objects.filter(
            Q(category__name='Electronics') | Q(price__lt=1000)
        ).order_by('id')

        self.stdout.write(self.style.SUCCESS(
            f"\nProducts in Electronics OR priced under ₹1000  (total: {products.count()}):\n"
        ))

        # Paginate: 5 products per page, using Django's built-in Paginator
        paginator = Paginator(products, 5)
        page_number = options['page']
        page_obj = paginator.get_page(page_number)

        self.stdout.write(f"--- Page {page_obj.number} of {paginator.num_pages} ---")
        for p in page_obj:
            self.stdout.write(f"  - {p.name}  |  ₹{p.price}  |  {p.category.name}")

        self.stdout.write(self.style.WARNING(
            "\nQuery used: Product.objects.filter(Q(category__name='Electronics') | Q(price__lt=1000))"
        ))
        self.stdout.write(self.style.WARNING(
            "Paginated with: Paginator(products, 5)"
        ))
        self.stdout.write(self.style.WARNING(
            f"\nTip: run again with --page 2 to see the next 5 results"
        ))
