from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'

urlpatterns = [
    # Template views
    path('', views.HomeView.as_view(), name='home'),
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),

    # API views
    path('register/', views.RegisterAPIView.as_view(), name='api_register'),
    path('login/', views.LoginAPIView.as_view(), name='api_login'),
    path('logout/', views.LogoutAPIView.as_view(), name='api_logout'),
    path('donor/profile/', views.DonorProfileView.as_view(), name='donor_profile'),
    path('admin/donors/', views.AdminDonorListView.as_view(), name='admin_donors'),
    path('admin/donors/<int:pk>/', views.AdminDonorUpdateView.as_view(), name='admin_donor_update'),
    path('admin/statistics/', views.AdminStatisticsView.as_view(), name='admin_statistics'),
    path('admin/donors/search/', views.AdminDonorSearchView.as_view(), name='admin_donor_search'),
]