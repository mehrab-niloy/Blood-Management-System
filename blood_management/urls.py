"""
URL configuration for blood_management project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('admin/', include('admin_panel.urls')),
    path('donor/', include('donor.urls')),
    path('', include('accounts.urls', namespace='web_accounts')),
    path('api/auth/', include('accounts.urls', namespace='api_accounts')),
    path('api/', include('bloodbank.urls')),
    path('api/', include('donations.urls')),
    path('api/', include('blood_requests.urls')),
]
