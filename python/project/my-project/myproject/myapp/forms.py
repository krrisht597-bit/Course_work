from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from .models import ContactMessage, Order


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your name', 'class': 'form__input'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Your email', 'class': 'form__input'}),
            'message': forms.Textarea(attrs={
                'placeholder': 'Your message',
                'class': 'form__input form__textarea',
                'rows': 5
            }),
        }


class StyledAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'placeholder': 'Username', 'class': 'form__input'})
        self.fields['password'].widget.attrs.update({'placeholder': 'Password', 'class': 'form__input'})


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(
        attrs={'placeholder': 'Your email', 'class': 'form__input'}
    ))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'placeholder': 'Username', 'class': 'form__input'})
        self.fields['password1'].widget.attrs.update({'placeholder': 'Password', 'class': 'form__input'})
        self.fields['password2'].widget.attrs.update({'placeholder': 'Confirm password', 'class': 'form__input'})

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['full_name', 'email', 'phone', 'address', 'city', 'pincode']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Full name', 'class': 'form__input'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Email', 'class': 'form__input'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Phone number', 'class': 'form__input'}),
            'address': forms.TextInput(attrs={'placeholder': 'Address', 'class': 'form__input'}),
            'city': forms.TextInput(attrs={'placeholder': 'City', 'class': 'form__input'}),
            'pincode': forms.TextInput(attrs={'placeholder': 'Pincode', 'class': 'form__input'}),
        }
