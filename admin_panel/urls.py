from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='admin_dashboard'),
    # Blood Banks
    path('blood-banks/', views.blood_bank_list, name='admin_blood_bank_list'),
    path('blood-banks/add/', views.blood_bank_add, name='admin_blood_bank_add'),
    path('blood-banks/<int:pk>/edit/', views.blood_bank_edit, name='admin_blood_bank_edit'),
    path('blood-banks/<int:pk>/delete/', views.blood_bank_delete, name='admin_blood_bank_delete'),
    # Donors
    path('donors/', views.donor_list, name='admin_donor_list'),
    path('donors/<int:pk>/edit/', views.donor_edit, name='admin_donor_edit'),
    # Blood Requests
    path('requests/', views.blood_request_list, name='admin_blood_request_list'),
    path('requests/<int:pk>/approve/', views.blood_request_approve, name='admin_blood_request_approve'),
    path('requests/<int:pk>/reject/', views.blood_request_reject, name='admin_blood_request_reject'),
    # Donations
    path('donations/', views.donation_list, name='admin_donation_list'),
    path('donations/<int:pk>/approve/', views.donation_approve, name='admin_donation_approve'),
    path('donations/<int:pk>/reject/', views.donation_reject, name='admin_donation_reject'),
]