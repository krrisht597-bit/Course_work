from django import forms

from .models import InfluencerProfile


class InfluencerProfileForm(forms.ModelForm):
    """
    TASK 3: Form used on the profile edit page so users can update their
    display name, bio, and upload a new profile picture.

    TASK 5: phone_number is included so users can change it, and it is
    validated (via the model's RegexValidator + the clean_phone_number
    method below) to make sure it is exactly 10 digits.
    """

    class Meta:
        model = InfluencerProfile
        fields = ['display_name', 'bio', 'profile_pic', 'phone_number']
        widgets = {
            'display_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your display name',
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Tell people about yourself...',
            }),
            'profile_pic': forms.ClearableFileInput(attrs={
                'class': 'form-control',
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '10-digit phone number',
                'maxlength': '10',
            }),
        }

    def clean_phone_number(self):
        """
        TASK 5 constraint: show a clear error message if the phone number
        is not exactly 10 digits (empty is allowed since the field is
        optional/blank=True on the model).
        """
        phone = self.cleaned_data.get('phone_number', '').strip()
        if phone and (not phone.isdigit() or len(phone) != 10):
            raise forms.ValidationError(
                'Please enter a valid 10-digit phone number (digits only, no spaces or symbols).'
            )
        return phone
