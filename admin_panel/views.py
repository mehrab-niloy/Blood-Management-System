from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Count, Q
from accounts.models import User, DonorProfile
from bloodbank.models import BloodBank
from donations.models import Donation
from blood_requests.models import BloodRequest
from .decorators import admin_required
from .forms import BloodBankForm, DonorProfileForm

@admin_required
def dashboard(request):
    # Statistics
    total_admins = User.objects.filter(role='admin').count()
    total_donors = User.objects.filter(role='donor').count()
    total_blood_banks = BloodBank.objects.count()
    total_donations = Donation.objects.count()
    total_requests = BloodRequest.objects.count()
    approved_donations = Donation.objects.filter(status='approved').count()
    approved_requests = BloodRequest.objects.filter(status='approved').count()

    # Recent activities (last 10)
    recent_donations = Donation.objects.select_related('donor', 'blood_bank').order_by('-donation_date')[:10]
    recent_requests = BloodRequest.objects.select_related('requester', 'blood_bank').order_by('-request_date')[:10]

    context = {
        'total_admins': total_admins,
        'total_donors': total_donors,
        'total_blood_banks': total_blood_banks,
        'total_donations': total_donations,
        'total_requests': total_requests,
        'approved_donations': approved_donations,
        'approved_requests': approved_requests,
        'recent_donations': recent_donations,
        'recent_requests': recent_requests,
    }
    return render(request, 'admin/dashboard.html', context)

# Blood Banks Management
@admin_required
def blood_bank_list(request):
    blood_banks = BloodBank.objects.all()
    return render(request, 'admin/blood_bank_list.html', {'blood_banks': blood_banks})

@admin_required
def blood_bank_add(request):
    if request.method == 'POST':
        form = BloodBankForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Blood bank added successfully.')
            return redirect('admin_blood_bank_list')
    else:
        form = BloodBankForm()
    return render(request, 'admin/blood_bank_form.html', {'form': form, 'title': 'Add Blood Bank'})

@admin_required
def blood_bank_edit(request, pk):
    blood_bank = get_object_or_404(BloodBank, pk=pk)
    if request.method == 'POST':
        form = BloodBankForm(request.POST, instance=blood_bank)
        if form.is_valid():
            form.save()
            messages.success(request, 'Blood bank updated successfully.')
            return redirect('admin_blood_bank_list')
    else:
        form = BloodBankForm(instance=blood_bank)
    return render(request, 'admin/blood_bank_form.html', {'form': form, 'title': 'Edit Blood Bank'})

@admin_required
def blood_bank_delete(request, pk):
    blood_bank = get_object_or_404(BloodBank, pk=pk)
    if request.method == 'POST':
        blood_bank.delete()
        messages.success(request, 'Blood bank deleted successfully.')
        return redirect('admin_blood_bank_list')
    return render(request, 'admin/blood_bank_confirm_delete.html', {'blood_bank': blood_bank})

# Donors Management
@admin_required
def donor_list(request):
    query = request.GET.get('q', '')
    blood_type_filter = request.GET.get('blood_type', '')
    donors = User.objects.filter(role='donor').select_related('donor_profile')
    if query:
        donors = donors.filter(
            Q(username__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(email__icontains=query)
        )
    if blood_type_filter:
        donors = donors.filter(donor_profile__blood_type=blood_type_filter)
    return render(request, 'admin/donor_list.html', {
        'donors': donors,
        'query': query,
        'blood_type_filter': blood_type_filter,
        'blood_types': DonorProfile.BLOOD_TYPE_CHOICES
    })

@admin_required
def donor_edit(request, pk):
    user = get_object_or_404(User, pk=pk, role='donor')
    profile = user.donor_profile
    if request.method == 'POST':
        form = DonorProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Donor profile updated successfully.')
            return redirect('admin_donor_list')
    else:
        form = DonorProfileForm(instance=profile)
    return render(request, 'admin/donor_form.html', {'form': form, 'user': user, 'title': 'Edit Donor Profile'})

# Blood Requests Management
@admin_required
def blood_request_list(request):
    requests = BloodRequest.objects.select_related('requester', 'blood_bank').all()
    return render(request, 'admin/blood_request_list.html', {'requests': requests})

@admin_required
def blood_request_approve(request, pk):
    blood_request = get_object_or_404(BloodRequest, pk=pk)
    if blood_request.status == 'pending':
        blood_request.status = 'approved'
        blood_request.save()
        messages.success(request, 'Blood request approved.')
    return redirect('admin_blood_request_list')

@admin_required
def blood_request_reject(request, pk):
    blood_request = get_object_or_404(BloodRequest, pk=pk)
    if blood_request.status == 'pending':
        blood_request.status = 'rejected'
        blood_request.save()
        messages.success(request, 'Blood request rejected.')
    return redirect('admin_blood_request_list')

# Donations Management
@admin_required
def donation_list(request):
    donations = Donation.objects.select_related('donor', 'blood_bank').all()
    return render(request, 'admin/donation_list.html', {'donations': donations})

@admin_required
def donation_approve(request, pk):
    donation = get_object_or_404(Donation, pk=pk)
    if donation.status == 'pending':
        donation.status = 'approved'
        donation.save()
        messages.success(request, 'Donation approved.')
    return redirect('admin_donation_list')

@admin_required
def donation_reject(request, pk):
    donation = get_object_or_404(Donation, pk=pk)
    if donation.status == 'pending':
        donation.status = 'rejected'
        donation.save()
        messages.success(request, 'Donation rejected.')
    return redirect('admin_donation_list')
