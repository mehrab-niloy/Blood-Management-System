from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum
from django.views import View
from django.utils.decorators import method_decorator
from admin_panel.decorators import donor_required
from accounts.forms import DonorProfileUpdateForm, DonationRequestForm
from accounts.models import DonorProfile
from bloodbank.models import BloodBank
from donations.models import Donation
from blood_requests.models import BloodRequest

class DonorDashboardView(View):
    @method_decorator(donor_required)
    def get(self, request):
        # Get donor profile
        profile = get_object_or_404(DonorProfile, user=request.user)

        # Aggregate blood stock from all banks
        blood_stock = {}
        for bank in BloodBank.objects.all():
            for blood_type, quantity in bank.current_stock.items():
                # Log for debugging
                print(f"Blood type: {blood_type}, Quantity: {quantity}, Type: {type(quantity)}")
                blood_stock[blood_type] = blood_stock.get(blood_type, 0) + int(quantity)

        # Recent donations (last 5)
        recent_donations = Donation.objects.filter(donor=request.user).order_by('-donation_date')[:5]

        # Pending requests
        pending_requests = BloodRequest.objects.filter(requester=request.user, status='pending')

        context = {
            'profile': profile,
            'blood_stock': blood_stock,
            'recent_donations': recent_donations,
            'pending_requests': pending_requests,
        }
        return render(request, 'donor/dashboard.html', context)

class DonorProfileUpdateView(View):
    @method_decorator(donor_required)
    def get(self, request):
        profile = get_object_or_404(DonorProfile, user=request.user)
        form = DonorProfileUpdateForm(instance=profile)
        return render(request, 'donor/profile_update.html', {'form': form})

    @method_decorator(donor_required)
    def post(self, request):
        profile = get_object_or_404(DonorProfile, user=request.user)
        form = DonorProfileUpdateForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('donor_dashboard')
        return render(request, 'donor/profile_update.html', {'form': form})

class DonationHistoryView(View):
    @method_decorator(donor_required)
    def get(self, request):
        donations = Donation.objects.filter(donor=request.user).order_by('-donation_date')
        return render(request, 'donor/donation_history.html', {'donations': donations})

class MakeDonationRequestView(View):
    @method_decorator(donor_required)
    def get(self, request):
        form = DonationRequestForm(initial={'user': request.user})
        return render(request, 'donor/make_donation_request.html', {'form': form})

    @method_decorator(donor_required)
    def post(self, request):
        form = DonationRequestForm(request.POST, initial={'user': request.user})
        if form.is_valid():
            donation = form.save(commit=False)
            donation.donor = request.user
            donation.status = 'pending'
            donation.save()
            messages.success(request, 'Donation request submitted successfully!')
            return redirect('donor_dashboard')
        return render(request, 'donor/make_donation_request.html', {'form': form})

class BloodRequestsView(View):
    @method_decorator(donor_required)
    def get(self, request):
        requests = BloodRequest.objects.filter(requester=request.user).order_by('-request_date')
        return render(request, 'donor/blood_requests.html', {'requests': requests})
