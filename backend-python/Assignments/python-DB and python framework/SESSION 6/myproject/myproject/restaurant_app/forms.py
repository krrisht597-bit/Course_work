from django import forms
from django.core.validators import MinLengthValidator, EmailValidator


class AddRestaurantForm(forms.Form):
    """
    Task 1: Basic form with restaurant name, cuisine type, contact email.
    Task 3: Validation -> restaurant name min 3 chars, contact email must be valid.
    """

    restaurant_name = forms.CharField(
        max_length=100,
        validators=[MinLengthValidator(3, message="Restaurant name must be at least 3 characters long.")],
        widget=forms.TextInput(attrs={"placeholder": "Enter restaurant name"}),
        label="Restaurant Name",
    )

    cuisine_type = forms.CharField(
        max_length=50,
        widget=forms.TextInput(attrs={"placeholder": "e.g. Italian, Indian, Chinese"}),
        label="Cuisine Type",
    )

    contact_email = forms.EmailField(
        validators=[EmailValidator(message="Please enter a valid email address.")],
        widget=forms.EmailInput(attrs={"placeholder": "owner@example.com"}),
        label="Contact Email",
    )
