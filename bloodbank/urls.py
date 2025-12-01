from django.urls import path
from . import views

app_name = 'bloodbank'

urlpatterns = [
    path('blood-banks/', views.BloodBankListCreateView.as_view(), name='blood_bank_list_create'),
    path('blood-banks/<int:pk>/', views.BloodBankDetailView.as_view(), name='blood_bank_detail'),
]