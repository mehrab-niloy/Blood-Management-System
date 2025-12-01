from django.urls import path
from . import views

app_name = 'blood_requests'

urlpatterns = [
    path('donor/requests/', views.DonorBloodRequestListCreateView.as_view(), name='donor_requests'),
    path('admin/requests/', views.AdminBloodRequestListView.as_view(), name='admin_requests'),
    path('admin/requests/<int:pk>/approve/', views.AdminBloodRequestApproveView.as_view(), name='admin_request_approve'),
    path('admin/requests/<int:pk>/reject/', views.AdminBloodRequestRejectView.as_view(), name='admin_request_reject'),
]