from django.urls import path
from . import views

app_name = 'donations'

urlpatterns = [
    path('donor/donations/', views.DonorDonationListCreateView.as_view(), name='donor_donations'),
    path('admin/donations/', views.AdminDonationListView.as_view(), name='admin_donations'),
    path('admin/donations/<int:pk>/approve/', views.AdminDonationApproveView.as_view(), name='admin_donation_approve'),
]