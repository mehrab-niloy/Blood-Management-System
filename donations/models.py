from django.db import models
from django.core.validators import MinValueValidator
from accounts.models import User
from bloodbank.models import BloodBank

class Donation(models.Model):
    BLOOD_TYPE_CHOICES = [
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
        ('O+', 'O+'),
        ('O-', 'O-'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    donor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='donations')
    blood_bank = models.ForeignKey(BloodBank, on_delete=models.CASCADE, related_name='donations')
    donation_date = models.DateTimeField(auto_now_add=True)
    blood_type = models.CharField(max_length=3, choices=BLOOD_TYPE_CHOICES)
    quantity_ml = models.IntegerField(validators=[MinValueValidator(1)])
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True)

    class Meta:
        db_table = 'donation'
