from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, DonorProfile
from bloodbank.models import BloodBank
from donations.models import Donation
from blood_requests.models import BloodRequest

class CustomUserCreationForm(forms.ModelForm):
    full_name = forms.CharField(max_length=100, required=True)
    role = forms.ChoiceField(choices=User.ROLE_CHOICES, required=True)
    age = forms.IntegerField(min_value=1, max_value=120, required=True)
    gender = forms.ChoiceField(choices=User.GENDER_CHOICES, required=True)
    password1 = forms.CharField(widget=forms.PasswordInput, label='Password')
    password2 = forms.CharField(widget=forms.PasswordInput, label='Confirm Password')

    class Meta:
        model = User
        fields = ('full_name', 'username', 'email', 'role', 'age', 'gender', 'password1', 'password2')

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError('Passwords do not match')
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        full_name = self.cleaned_data['full_name']
        name_parts = full_name.split(' ', 1)
        user.first_name = name_parts[0]
        user.last_name = name_parts[1] if len(name_parts) > 1 else ''
        user.role = self.cleaned_data['role']
        user.age = self.cleaned_data['age']
        user.gender = self.cleaned_data['gender']
        if commit:
            user.save()
        return user

class DonorProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = DonorProfile
        fields = ['blood_type', 'phone', 'address', 'date_of_birth', 'emergency_contact', 'medical_history']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'address': forms.Textarea(attrs={'rows': 3}),
            'medical_history': forms.Textarea(attrs={'rows': 3}),
        }

class DonationRequestForm(forms.ModelForm):
    blood_bank = forms.ModelChoiceField(queryset=BloodBank.objects.all(), empty_label="Select Blood Bank")

    class Meta:
        model = Donation
        fields = ['blood_bank', 'blood_type', 'quantity_ml', 'notes']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set blood_type to user's blood type if available
        if 'user' in kwargs.get('initial', {}):
            user = kwargs['initial']['user']
            if hasattr(user, 'donor_profile'):
                self.fields['blood_type'].initial = user.donor_profile.blood_type