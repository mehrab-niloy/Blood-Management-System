from django.db import models
from django.core.validators import MinValueValidator

class BloodBank(models.Model):
    name = models.CharField(max_length=255, unique=True)
    location = models.CharField(max_length=255)
    contact_info = models.TextField()
    capacity = models.IntegerField(validators=[MinValueValidator(1)])
    current_stock = models.JSONField(default=dict)

    class Meta:
        db_table = 'blood_bank'
