from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm


# Task 2: List view — shows all products in a table with Edit/Delete buttons
def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})


# Task 1: Add view — uses ProductForm (ModelForm) to add a new product
def product_add(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'products/product_form.html', {'form': form, 'title': 'Add Product'})


# Task 3: Edit view — pre-filled ModelForm, updates existing product on save
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'products/product_form.html', {'form': form, 'title': 'Edit Product'})


# Task 4: Delete confirmation page — shows product name with Yes/Cancel options
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
    return render(request, 'products/product_confirm_delete.html', {'product': product})
