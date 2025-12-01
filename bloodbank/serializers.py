from rest_framework import serializers
from .models import BloodBank

class BloodBankSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodBank
        fields = ['id', 'name', 'location', 'contact_info', 'capacity', 'current_stock']