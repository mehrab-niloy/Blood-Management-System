from rest_framework import serializers
from .models import Donation
from accounts.serializers import UserSerializer
from bloodbank.serializers import BloodBankSerializer

class DonationSerializer(serializers.ModelSerializer):
    donor = UserSerializer(read_only=True)
    blood_bank = BloodBankSerializer(read_only=True)

    class Meta:
        model = Donation
        fields = ['id', 'donor', 'blood_bank', 'donation_date', 'blood_type', 'quantity_ml', 'status', 'notes']
        read_only_fields = ['donation_date']

class DonationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Donation
        fields = ['blood_bank', 'blood_type', 'quantity_ml', 'notes']
        read_only_fields = ['donor', 'status']