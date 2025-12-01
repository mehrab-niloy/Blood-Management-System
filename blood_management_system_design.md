# Blood Management System Architecture Design

## Overview
A Django-based Blood Management System with DRF APIs for backend and Django templates for frontend. Supports role-based access for Admins and Donors, managing blood banks, donations, and requests.

## Database Models

### User Model (Custom User)
- **Fields**: id (AutoField), username (CharField, unique), email (EmailField, unique), first_name (CharField), last_name (CharField), role (CharField: choices=['admin', 'donor']), is_active (BooleanField), date_joined (DateTimeField)
- **Constraints**: Email unique, role required
- **Relationships**: OneToOne with DonorProfile if role='donor'

### DonorProfile Model
- **Fields**: user (OneToOneField to User), blood_type (CharField: choices=['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']), phone (CharField), address (TextField), date_of_birth (DateField), emergency_contact (CharField), medical_history (TextField)
- **Constraints**: Blood type required, phone unique
- **Relationships**: ForeignKey to User

### BloodBank Model
- **Fields**: id (AutoField), name (CharField), location (CharField), contact_info (TextField), capacity (IntegerField), current_stock (JSONField: e.g., {'A+': 50})
- **Constraints**: Name unique, capacity > 0
- **Relationships**: None direct, but linked via Donations

### Donation Model
- **Fields**: id (AutoField), donor (ForeignKey to User), blood_bank (ForeignKey to BloodBank), donation_date (DateTimeField), blood_type (CharField), quantity_ml (IntegerField), status (CharField: choices=['pending', 'approved', 'rejected']), notes (TextField)
- **Constraints**: Quantity > 0, status default 'pending'
- **Relationships**: ForeignKey to User (donor), ForeignKey to BloodBank

### BloodRequest Model
- **Fields**: id (AutoField), requester (ForeignKey to User), blood_bank (ForeignKey to BloodBank), blood_type (CharField), quantity_ml (IntegerField), urgency (CharField: choices=['low', 'medium', 'high']), request_date (DateTimeField), status (CharField: choices=['pending', 'approved', 'fulfilled', 'rejected']), notes (TextField)
- **Constraints**: Quantity > 0, urgency default 'medium'
- **Relationships**: ForeignKey to User (requester), ForeignKey to BloodBank

## API Endpoints (DRF)

### Authentication
- POST /api/auth/login/ - Login (JWT token)
- POST /api/auth/register/ - Register (role-based)
- POST /api/auth/logout/ - Logout

### Admin Endpoints
- GET /api/admin/blood-banks/ - List blood banks
- POST /api/admin/blood-banks/ - Create blood bank
- PUT /api/admin/blood-banks/{id}/ - Update blood bank
- DELETE /api/admin/blood-banks/{id}/ - Delete blood bank
- GET /api/admin/donors/ - List donors
- PUT /api/admin/donors/{id}/ - Update donor profile
- GET /api/admin/requests/ - List blood requests
- PUT /api/admin/requests/{id}/approve/ - Approve request
- PUT /api/admin/requests/{id}/reject/ - Reject request
- GET /api/admin/donations/ - List donations
- PUT /api/admin/donations/{id}/approve/ - Approve donation

### Donor Endpoints
- GET /api/donor/profile/ - Get profile
- PUT /api/donor/profile/ - Update profile
- POST /api/donor/donations/ - Request donation
- GET /api/donor/donations/ - View donation history
- GET /api/donor/requests/ - View own requests

## Frontend Structure (Django Templates)

### Views
- AdminDashboardView: Displays stats, manage entities
- DonorDashboardView: Profile, history, request forms
- BloodBankListView: Search and list blood banks
- DonationFormView: Form for donation request
- RequestFormView: Form for blood request

### Templates
- base.html: Base template with navigation, responsive CSS
- admin/dashboard.html: Tables for management
- donor/dashboard.html: Profile cards, history list
- forms/donation_form.html: Form with validation
- search/blood_bank_search.html: Search bar, results list

### Responsive Design
- Use Bootstrap for grids, modals, forms
- Media queries for mobile/desktop

## Role-Based Access
- Admins: Full CRUD on all models
- Donors: Read/update own profile, create donations/requests, view history
- Permissions: Custom permissions in DRF, Django groups

## Validation and Security
- Model validators for blood types, quantities
- API serializers with validation
- CSRF protection, input sanitization
- Rate limiting on APIs

## Architecture Diagram

```mermaid
graph TD
    A[User] --> B[DonorProfile]
    A --> C[BloodRequest]
    A --> D[Donation]
    E[BloodBank] --> D
    E --> C
    F[Admin] --> G[Manage BloodBanks]
    F --> H[Manage Requests]
    F --> I[Manage Donations]
```

## Technical Specification
- Django 4.x, DRF 3.x, PostgreSQL
- JWT for API auth, Django auth for templates
- Celery for async tasks (e.g., notifications)
- Testing: Unit tests for models/views, API tests
- Deployment: Docker, Nginx, Gunicorn