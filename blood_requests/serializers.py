from rest_framework import serializers
from .models import BloodRequest
from accounts.serializers import UserSerializer
from bloodbank.serializers import BloodBankSerializer

class BloodRequestSerializer(serializers.ModelSerializer):
    requester = UserSerializer(read_only=True)
    blood_bank = BloodBankSerializer(read_only=True)

    class Meta:
        model = BloodRequest
        fields = ['id', 'requester', 'blood_bank', 'blood_type', 'quantity_ml', 'urgency', 'request_date', 'status', 'notes']
        read_only_fields = ['request_date']

class BloodRequestCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodRequest
        fields = ['blood_bank', 'blood_type', 'quantity_ml', 'urgency', 'notes']
        read_only_fields = ['requester', 'status']