from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
import razorpay
from .models import Product, Order, OrderItem
from .forms import ContactForm, SignUpForm, CheckoutForm

razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


def home(request):
    products = Product.objects.filter(featured=True)
    return render(request, 'index.html', {'products': products})


def categories(request):
    products = Product.objects.all()
    return render(request, 'categories.html', {'products': products})


def about(request):
    return render(request, 'about.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent! We'll get back to you soon.")
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})


def search(request):
    query = request.GET.get('q', '').strip()
    products = Product.objects.filter(name__icontains=query) if query else Product.objects.none()
    return render(request, 'search.html', {'products': products, 'query': query})


def add_to_cart(request, product_id):
    get_object_or_404(Product, id=product_id)
    cart = request.session.get('cart', {})
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    request.session['cart'] = cart
    messages.success(request, "Product added to your cart!")

    next_url = request.POST.get('next', '')
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        return redirect(next_url)
    return redirect('home')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    key = str(product_id)
    if key in cart:
        del cart[key]
        request.session['cart'] = cart
    return redirect('cart')


def cart_view(request):
    items, total = _get_cart_items(request)
    return render(request, 'cart.html', {'items': items, 'total': total})


def _get_cart_items(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for pid, qty in cart.items():
        try:
            product = Product.objects.get(id=pid)
        except Product.DoesNotExist:
            continue
        subtotal = product.price * qty
        total += subtotal
        items.append({'product': product, 'quantity': qty, 'subtotal': subtotal})
    return items, total


def signup(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, f"Welcome, {user.username}! Your account has been created.")
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})


@login_required
def checkout(request):
    items, total = _get_cart_items(request)
    if not items:
        messages.error(request, "Your cart is empty.")
        return redirect('cart')

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # 1. Save the order in our DB first, payment still pending
            order = form.save(commit=False)
            order.user = request.user
            order.total = total
            order.status = 'pending_payment'
            order.payment_status = 'pending'
            order.save()
            for item in items:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    product_name=item['product'].name,
                    price=item['product'].price,
                    quantity=item['quantity'],
                )

            # 2. Create a matching order on Razorpay's side
            amount_paise = int(total * 100)  # Razorpay wants the amount in paise
            try:
                razorpay_order = razorpay_client.order.create({
                    'amount': amount_paise,
                    'currency': 'INR',
                    'receipt': f'order_{order.id}',
                    'payment_capture': 1,
                })
            except Exception:
                order.status = 'cancelled'
                order.save()
                messages.error(request, "Couldn't start the payment. Please check your Razorpay API keys and try again.")
                return redirect('checkout')

            order.razorpay_order_id = razorpay_order['id']
            order.save()

            # 3. Show the Razorpay payment popup
            return render(request, 'checkout_payment.html', {
                'order': order,
                'razorpay_key_id': settings.RAZORPAY_KEY_ID,
                'razorpay_order_id': razorpay_order['id'],
                'amount_paise': amount_paise,
            })
    else:
        initial = {'email': request.user.email, 'full_name': request.user.username}
        form = CheckoutForm(initial=initial)

    return render(request, 'checkout.html', {'form': form, 'items': items, 'total': total})


@login_required
@require_POST
def payment_verify(request):
    razorpay_order_id = request.POST.get('razorpay_order_id', '')
    razorpay_payment_id = request.POST.get('razorpay_payment_id', '')
    razorpay_signature = request.POST.get('razorpay_signature', '')

    order = get_object_or_404(Order, razorpay_order_id=razorpay_order_id, user=request.user)

    try:
        razorpay_client.utility.verify_payment_signature({
            'razorpay_order_id': razorpay_order_id,
            'razorpay_payment_id': razorpay_payment_id,
            'razorpay_signature': razorpay_signature,
        })
    except razorpay.errors.SignatureVerificationError:
        order.payment_status = 'failed'
        order.status = 'cancelled'
        order.save()
        messages.error(request, "Payment verification failed. Please try again.")
        return redirect('payment_failed', order_id=order.id)

    order.payment_status = 'paid'
    order.status = 'placed'
    order.razorpay_payment_id = razorpay_payment_id
    order.razorpay_signature = razorpay_signature
    order.save()

    request.session['cart'] = {}
    _send_order_confirmation_email(order)

    messages.success(request, f"Payment successful! Order #{order.id} has been placed.")
    return redirect('order_detail', order_id=order.id)


@login_required
def payment_failed(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'payment_failed.html', {'order': order})


def _send_order_confirmation_email(order):
    lines = [f"Hi {order.full_name},", "", f"Thanks for your order! Here's your receipt for Order #{order.id}.", ""]
    for item in order.items.all():
        lines.append(f"- {item.product_name} x{item.quantity} = ${item.subtotal}")
    lines += [
        "",
        f"Total paid: ${order.total}",
        "",
        f"Shipping to: {order.address}, {order.city} - {order.pincode}",
        "",
        "We'll notify you when your order ships.",
    ]
    send_mail(
        subject=f"Order Confirmation #{order.id} | Modern Jackets",
        message="\n".join(lines),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[order.email],
        fail_silently=True,
    )


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'my_orders.html', {'orders': orders})


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'order_detail.html', {'order': order})
