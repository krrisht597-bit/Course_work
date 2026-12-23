from django.shortcuts import render
from .forms import AddRestaurantForm


def add_restaurant(request):
    """
    Task 1: Render the form using GET.
    Task 2: Handle submission using POST and pass data to a success page.
    Task 3: Validation errors are available via form.errors in the template.
    Task 4: CSRF protection is handled via {% csrf_token %} in the template.
    """
    if request.method == "POST":
        form = AddRestaurantForm(request.POST)
        if form.is_valid():
            # Data is valid -> show it on a new page (success page)
            return render(
                request,
                "restaurant_app/success.html",
                {"data": form.cleaned_data},
            )
        # If invalid, fall through and re-render same page with errors
    else:
        form = AddRestaurantForm()

    return render(request, "restaurant_app/add_restaurant.html", {"form": form})
