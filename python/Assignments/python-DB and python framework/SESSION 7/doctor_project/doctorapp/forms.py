from django import forms
from .models import Doctor


class DoctorForm(forms.ModelForm):
    """
    ModelForm automatically generates form fields based on the Doctor model.
    Benefits:
    1. No need to manually define each field (CharField, EmailField, etc.)
    2. Automatic validation based on model field types (e.g. EmailField validates email format)
    3. Built-in save() method to directly save form data into the database
    4. Keeps code DRY - single source of truth (the model) for both DB schema and form
    """

    class Meta:
        model = Doctor
        fields = ['name', 'email', 'phone_number', 'specialization',
                  'experience_years', 'qualification', 'address']

        # Optional: customize widgets for better UI/UX
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter doctor name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'doctor@example.com'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '03XXXXXXXXX'}),
            'specialization': forms.Select(attrs={'class': 'form-control'}),
            'experience_years': forms.NumberInput(attrs={'class': 'form-control'}),
            'qualification': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'MBBS, FCPS...'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

        labels = {
            'experience_years': 'Years of Experience',
        }

    # Optional: custom field-level validation example
    def clean_phone_number(self):
        phone = self.cleaned_data.get('phone_number')
        if not phone.isdigit():
            raise forms.ValidationError("Phone number must contain digits only.")
        if len(phone) < 10:
            raise forms.ValidationError("Phone number must be at least 10 digits.")
        return phone
