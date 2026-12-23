from django.shortcuts import render
from django.db.models import Q, Count
from django.core.paginator import Paginator
from .models import Restaurant, Movie, Product


def home(request):
    return render(request, 'core/home.html')


# Task 1 as a web page
def restaurants_view(request):
    restaurants = Restaurant.objects.filter(cuisine='Chinese', rating__gt=4)
    return render(request, 'core/restaurants.html', {'restaurants': restaurants})


# Task 3 as a web page
def movies_view(request):
    movies = Movie.objects.annotate(review_count=Count('reviews'))
    return render(request, 'core/movies.html', {'movies': movies})


# Task 5: Q() objects + Paginator, 5 products per page
def products_paginated_view(request):
    product_list = Product.objects.select_related('category').filter(
        Q(category__name='Electronics') | Q(price__lt=1000)
    ).order_by('id')

    paginator = Paginator(product_list, 5)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    return render(request, 'core/products_paginated.html', {'page_obj': page_obj})
