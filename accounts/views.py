import logging
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView
from rest_framework import status, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from .forms import CustomUserCreationForm
from .serializers import RegisterSerializer, LoginSerializer, UserSerializer, DonorProfileSerializer
from .permissions import IsDonor, IsAdmin
from .models import DonorProfile, User
from donations.models import Donation
from blood_requests.models import BloodRequest
from bloodbank.models import BloodBank

logger = logging.getLogger(__name__)

class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        if user.role == 'admin':
            return redirect('admin_dashboard')
        else:
            return redirect('donor_dashboard')

class CustomLoginView(LoginView):
    template_name = 'registration/login.html'
    redirect_authenticated_user = True

    def get_redirect_url(self):
        return None

    def get_success_url(self):
        url = reverse_lazy('admin_dashboard') if self.request.user.role == 'admin' else reverse_lazy('donor_dashboard')
        logger.info(f"Login success URL: {url}, user role: {self.request.user.role}")
        return url

class CustomLogoutView(TemplateView):
    template_name = None  # Not using template

    def get(self, request, *args, **kwargs):
        logger.info("LogoutView GET method called")
        logout(request)
        return redirect(reverse_lazy('web_accounts:login'))

    def post(self, request, *args, **kwargs):
        logout(request)
        return redirect(reverse_lazy('web_accounts:login'))

class HomeView(TemplateView):
    template_name = 'home.html'

class RegisterAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            refresh = RefreshToken.for_user(user)
            return Response({
                'user': serializer.data,
                'tokens': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                }
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data
            refresh = RefreshToken.for_user(user)
            return Response({
                'user': UserSerializer(user).data,
                'tokens': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                }
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LogoutAPIView(APIView):
    def post(self, request):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"message": "Successfully logged out"}, status=status.HTTP_205_RESET_CONTENT)
        except Exception as e:
            return Response({"error": "Invalid token"}, status=status.HTTP_400_BAD_REQUEST)

class DonorProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = DonorProfileSerializer
    permission_classes = [IsAuthenticated, IsDonor]

    def get_object(self):
        return self.request.user.donor_profile

class AdminDonorListView(generics.ListAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    def get_queryset(self):
        return User.objects.filter(role='donor')

class AdminDonorUpdateView(generics.RetrieveUpdateAPIView):
    serializer_class = DonorProfileSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    def get_queryset(self):
        return DonorProfile.objects.all()

class AdminStatisticsView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request):
        total_donors = User.objects.filter(role='donor').count()
        total_admins = User.objects.filter(role='admin').count()
        total_blood_banks = BloodBank.objects.count()
        total_donations = Donation.objects.count()
        approved_donations = Donation.objects.filter(status='approved').count()
        total_requests = BloodRequest.objects.count()
        approved_requests = BloodRequest.objects.filter(status='approved').count()
        return Response({
            'total_donors': total_donors,
            'total_admins': total_admins,
            'total_blood_banks': total_blood_banks,
            'total_donations': total_donations,
            'approved_donations': approved_donations,
            'total_requests': total_requests,
            'approved_requests': approved_requests,
        })

class AdminDonorSearchView(generics.ListAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    def get_queryset(self):
        queryset = User.objects.filter(role='donor')
        blood_type = self.request.query_params.get('blood_type', None)
        if blood_type:
            queryset = queryset.filter(donor_profile__blood_type=blood_type)
        # For availability, perhaps check if they have donated recently, but for simplicity, just blood_type
        return queryset
