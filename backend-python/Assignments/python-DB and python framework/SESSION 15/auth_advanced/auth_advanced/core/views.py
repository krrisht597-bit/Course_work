from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.views import LoginView
from .models import Order, Product
from .forms import ProductForm


def home(request):
    return render(request, 'core/home.html')


# ------------------------------------------------------------------
# Task 1: "My Orders" page — only logged-in users can access it
# ------------------------------------------------------------------
@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'core/my_orders.html', {'orders': orders})


# ------------------------------------------------------------------
# Task 2: "Post Product" page — only users with the 'can_post_product'
# permission (i.e. members of the Seller group) can access it.
# Anyone else is sent to a friendly "no permission" page instead of
# a bare 403, so it's easy to demo.
# ------------------------------------------------------------------
@login_required
@permission_required('core.can_post_product', login_url='no_permission', raise_exception=False)
def post_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            return redirect('seller_dashboard')
    else:
        form = ProductForm()
    return render(request, 'core/post_product.html', {'form': form})


@login_required
def no_permission(request):
    return render(request, 'core/no_permission.html')


# ------------------------------------------------------------------
# Task 4: role-based dashboard redirect after login.
# This view is set as LOGIN_REDIRECT_URL, so Django sends every user
# here right after logging in, and we bounce them to the dashboard
# that matches their group.
# ------------------------------------------------------------------
@login_required
def dashboard_redirect(request):
    user = request.user
    if user.groups.filter(name='Seller').exists():
        return redirect('seller_dashboard')
    elif user.groups.filter(name='Buyer').exists():
        return redirect('buyer_dashboard')
    elif user.is_superuser:
        return redirect('/admin/')
    else:
        return render(request, 'core/no_dashboard.html')


@login_required
def seller_dashboard(request):
    my_products = Product.objects.filter(seller=request.user)
    return render(request, 'core/seller_dashboard.html', {'products': my_products})


@login_required
def buyer_dashboard(request):
    my_orders_list = Order.objects.filter(user=request.user)
    return render(request, 'core/buyer_dashboard.html', {'orders': my_orders_list})


class RoleAwareLoginView(LoginView):
    """Same as Django's built-in LoginView, just points at our styled template."""
    template_name = 'registration/login.html'
