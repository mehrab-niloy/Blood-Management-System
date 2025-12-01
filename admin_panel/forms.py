from django import forms
from bloodbank.models import BloodBank
from accounts.models import DonorProfile

class BloodBankForm(forms.ModelForm):
    class Meta:
        model = BloodBank
        fields = ['name', 'location', 'contact_info', 'capacity', 'current_stock']
        widgets = {
            'contact_info': forms.Textarea(attrs={'rows': 3}),
            'current_stock': forms.Textarea(attrs={'rows': 3, 'placeholder': 'e.g., {"A+": 50, "O-": 30}'}),
        }

class DonorProfileForm(forms.ModelForm):
    class Meta:
        model = DonorProfile
        fields = ['blood_type', 'phone', 'address', 'date_of_birth', 'emergency_contact', 'medical_history']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'medical_history': forms.Textarea(attrs={'rows': 3}),
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }