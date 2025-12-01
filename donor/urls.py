from django.urls import path
from . import views

urlpatterns = [
    path('', views.DonorDashboardView.as_view(), name='donor_dashboard'),
    path('profile/', views.DonorProfileUpdateView.as_view(), name='donor_profile_update'),
    path('donation-history/', views.DonationHistoryView.as_view(), name='donor_donation_history'),
    path('make-donation-request/', views.MakeDonationRequestView.as_view(), name='donor_make_donation_request'),
    path('blood-requests/', views.BloodRequestsView.as_view(), name='donor_blood_requests'),
]