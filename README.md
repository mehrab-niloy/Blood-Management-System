# Blood Management System

## Project Overview and Description

The Blood Management System is a comprehensive web application built with Django and Django REST Framework (DRF) designed to streamline blood donation and request processes. The system supports role-based access control with two primary user types: Administrators and Donors.

Key functionalities include:
- **Blood Bank Management**: Centralized management of blood banks, their locations, capacities, and current stock levels.
- **Donor Management**: Registration, profile management, and tracking of donor information including blood types and medical history.
- **Donation Tracking**: Recording and approving blood donations from donors to blood banks.
- **Blood Request System**: Handling requests for blood units with priority levels and approval workflows.
- **Real-time Stock Monitoring**: Tracking blood inventory across different blood types and locations.
- **Reporting and Analytics**: Administrative dashboards with statistics and recent activity monitoring.

The application provides both a web interface using Django templates and a REST API for programmatic access, making it suitable for integration with mobile apps or other systems.

## Features

### Admin Features
- **Dashboard**: Overview of system statistics including total users, blood banks, donations, and requests.
- **Blood Bank Management**: Create, read, update, and delete blood bank information.
- **Donor Management**: View and edit donor profiles, search donors.
- **Donation Approval**: Review and approve/reject donation requests from donors.
- **Request Management**: Handle blood requests, approve or reject based on availability.
- **Statistics**: View comprehensive statistics on system usage and blood inventory.

### Donor Features
- **Profile Management**: Update personal information, blood type, contact details, and medical history.
- **Donation Requests**: Submit donation requests to specific blood banks.
- **Request Blood**: Submit requests for blood units when needed.
- **Donation History**: View personal donation history and status.
- **Blood Stock View**: Check available blood stock across all blood banks.
- **Request Tracking**: Monitor the status of submitted blood requests.

### APIs
- RESTful API endpoints for all major operations.
- JWT-based authentication for secure API access.
- Role-based permissions ensuring users can only access appropriate data.
- Comprehensive CRUD operations for all entities.

## Technology Stack

- **Backend Framework**: Django 5.2.8
- **API Framework**: Django REST Framework (DRF) 3.x
- **Authentication**: JWT (JSON Web Tokens) via djangorestframework-simplejwt
- **Database**: SQLite (development), PostgreSQL (production recommended)
- **Frontend**: Django Templates with Bootstrap 5.3.0 for responsive design
- **Deployment**: Docker, Nginx, Gunicorn (recommended)
- **Additional Libraries**:
  - Django Admin for administrative interface
  - Django Forms for form handling
  - Django Messages for user notifications

## Installation and Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment tool (venv or virtualenv)

### Step-by-Step Installation

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd blood-management-system
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Database Setup**
   ```bash
   python manage.py migrate
   ```

5. **Create Superuser (Admin)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

7. **Access the Application**
   - Web Interface: http://localhost:8000
   - Admin Interface: http://localhost:8000/django-admin/
   - API Documentation: Available at API endpoints

### Configuration
- Update `settings.py` for production deployment
- Configure database settings for PostgreSQL in production
- Set `DEBUG = False` and configure `ALLOWED_HOSTS` for production
- Configure email settings for notifications (if implemented)

## Usage Guide

### Admin Dashboard Usage
1. **Login**: Access the admin dashboard at `/admin/` after logging in as an admin user.
2. **Overview**: View statistics cards showing totals for admins, donors, blood banks, donations, and requests.
3. **Recent Activities**: Monitor recent donations and blood requests with their statuses.
4. **Management Sections**:
   - **Blood Banks**: Add, edit, or delete blood bank information.
   - **Donors**: View donor profiles and edit their information.
   - **Blood Requests**: Review pending requests and approve/reject them.
   - **Donations**: Approve or reject donation submissions.

### Donor Dashboard Usage
1. **Login**: Access the donor dashboard at `/donor/` after logging in as a donor.
2. **Profile Management**: View and update personal information including blood type and contact details.
3. **Blood Stock**: Check available blood inventory across all blood banks.
4. **Donation History**: View recent donations with status indicators.
5. **Pending Requests**: Monitor submitted blood requests.
6. **Quick Actions**:
   - **Make Donation**: Submit a new donation request.
   - **View History**: Access complete donation history.
   - **My Requests**: View all blood requests.
   - **Update Profile**: Modify personal information.

### API Usage
The system provides REST APIs for programmatic access:

**Authentication**:
- Register: `POST /api/auth/register/`
- Login: `POST /api/auth/login/`
- Logout: `POST /api/auth/logout/`

**Example API Usage**:
```bash
# Login to get JWT token
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "donor1", "password": "password123"}'

# Use token for authenticated requests
curl -H "Authorization: Bearer <your-jwt-token>" \
  http://localhost:8000/api/donor/profile/
```

## API Documentation

### Authentication Endpoints
- `POST /api/auth/register/` - User registration (role-based)
- `POST /api/auth/login/` - User login (returns JWT tokens)
- `POST /api/auth/logout/` - User logout

### Admin Endpoints
- `GET /api/admin/blood-banks/` - List all blood banks
- `POST /api/admin/blood-banks/` - Create new blood bank
- `PUT /api/admin/blood-banks/{id}/` - Update blood bank
- `DELETE /api/admin/blood-banks/{id}/` - Delete blood bank
- `GET /api/admin/donors/` - List all donors
- `PUT /api/admin/donors/{id}/` - Update donor profile
- `GET /api/admin/requests/` - List all blood requests
- `PUT /api/admin/requests/{id}/approve/` - Approve blood request
- `PUT /api/admin/requests/{id}/reject/` - Reject blood request
- `GET /api/admin/donations/` - List all donations
- `PUT /api/admin/donations/{id}/approve/` - Approve donation

### Donor Endpoints
- `GET /api/donor/profile/` - Get donor profile
- `PUT /api/donor/profile/` - Update donor profile
- `POST /api/donor/donations/` - Create donation request
- `GET /api/donor/donations/` - View donation history
- `GET /api/donor/requests/` - View own blood requests

### Blood Bank Endpoints
- `GET /api/blood-banks/` - List/search blood banks
- `GET /api/blood-banks/{id}/` - Get blood bank details

## Screenshots

### Admin Dashboard
The admin dashboard displays key statistics in card format including total admins, donors, blood banks, donations, and requests. It features recent activity sections for donations and requests, and quick navigation buttons to management sections. The interface uses Bootstrap for responsive design with color-coded status badges.

### Donor Dashboard
The donor dashboard shows a personalized view with profile information, available blood stock overview, recent donations table, pending requests table, and quick action buttons. The layout is divided into cards for easy navigation, with responsive tables and status indicators.

### Login/Register Pages
Clean, Bootstrap-styled forms for user authentication with role-based registration options. The navigation bar dynamically shows appropriate links based on user role and authentication status.

### Blood Bank Management
Admin interface for managing blood banks with forms for adding/editing bank details including name, location, contact information, and capacity settings.

### Donation and Request Forms
User-friendly forms for donors to submit donation requests or blood requests, with validation and dropdown selections for blood types and urgency levels.

## Project Structure

```
blood-management-system/
├── blood_management/          # Main Django project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py           # Project configuration
│   ├── urls.py               # Main URL routing
│   └── wsgi.py
├── accounts/                  # User management app
│   ├── models.py             # User and DonorProfile models
│   ├── views.py              # Authentication and profile views
│   ├── serializers.py        # DRF serializers
│   ├── urls.py               # URL patterns
│   └── permissions.py        # Custom permissions
├── bloodbank/                 # Blood bank management
│   ├── models.py             # BloodBank model
│   ├── views.py              # CRUD views for blood banks
│   ├── serializers.py
│   └── urls.py
├── donations/                 # Donation management
│   ├── models.py             # Donation model
│   ├── views.py              # Donation CRUD views
│   ├── serializers.py
│   └── urls.py
├── blood_requests/            # Blood request management
│   ├── models.py             # BloodRequest model
│   ├── views.py              # Request CRUD views
│   ├── serializers.py
│   └── urls.py
├── admin_panel/               # Admin web interface
│   ├── views.py              # Template views for admin
│   ├── forms.py              # Django forms
│   └── urls.py
├── donor/                     # Donor web interface
│   ├── views.py              # Template views for donor
│   └── urls.py
├── templates/                 # HTML templates
│   ├── base.html             # Base template
│   ├── admin/                # Admin templates
│   └── donor/                # Donor templates
├── static/                    # Static files (CSS, JS, images)
├── db.sqlite3                 # SQLite database (development)
├── manage.py                  # Django management script
└── requirements.txt           # Python dependencies
```

## Database Models Overview

### User Model (accounts.User)
- **Fields**: id, username, email, first_name, last_name, role (admin/donor), is_active, date_joined
- **Purpose**: Custom user model extending Django's AbstractUser with role-based access

### DonorProfile Model (accounts.DonorProfile)
- **Fields**: user (OneToOne), blood_type, phone, address, date_of_birth, emergency_contact, medical_history
- **Purpose**: Extended profile information for donors

### BloodBank Model (bloodbank.BloodBank)
- **Fields**: id, name, location, contact_info, capacity, current_stock (JSON)
- **Purpose**: Stores blood bank information and inventory

### Donation Model (donations.Donation)
- **Fields**: id, donor, blood_bank, donation_date, blood_type, quantity_ml, status, notes
- **Purpose**: Records blood donation requests and their approval status

### BloodRequest Model (blood_requests.BloodRequest)
- **Fields**: id, requester, blood_bank, blood_type, quantity_ml, urgency, request_date, status, notes
- **Purpose**: Manages blood requests from donors with priority levels

## Deployment

### Environment Setup
1. Copy `.env.example` to `.env` and configure your production values:
   ```bash
   cp .env.example .env
   ```

2. Generate a secure SECRET_KEY for production:
   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(50))"
   ```

### Platform-Specific Deployment Instructions

#### Render Deployment
1. **Connect Repository**: Link your GitHub repository to Render
2. **Service Configuration**:
   - **Service Type**: Web Service
   - **Build Command**: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
   - **Start Command**: `gunicorn blood_management.wsgi:application --bind 0.0.0.0:$PORT`
3. **Environment Variables**:
   - Set all variables from `.env.example`
   - Add `RENDER_EXTERNAL_URL` to `ALLOWED_HOSTS`
4. **Database**: Use Render PostgreSQL database and set `DATABASE_URL`

#### Railway Deployment
1. **Connect Repository**: Link your GitHub repository to Railway
2. **Service Configuration**:
   - Railway auto-detects Python projects
   - Add build command: `pip install -r requirements.txt`
   - Add start command: `python manage.py migrate && gunicorn blood_management.wsgi:application --bind 0.0.0.0:$PORT`
3. **Environment Variables**: Set all variables from `.env.example`
4. **Database**: Use Railway PostgreSQL plugin and set `DATABASE_URL`

#### Heroku Deployment
1. **Install Heroku CLI** and login:
   ```bash
   heroku create your-app-name
   ```

2. **Configure Environment**:
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set DEBUG=False
   heroku config:set ALLOWED_HOSTS=your-app-name.herokuapp.com
   heroku config:set DATABASE_URL=your-database-url
   ```

3. **Deploy**:
   ```bash
   git push heroku main
   heroku run python manage.py migrate
   ```

4. **Heroku Procfile** (create this file):
   ```
   web: gunicorn blood_management.wsgi:application --bind 0.0.0.0:$PORT
   ```

### Docker Deployment
1. **Build Image**:
   ```bash
   docker build -t blood-management .
   ```

2. **Run Container**:
   ```bash
   docker run -p 8000:8000 --env-file .env blood-management
   ```

3. **For Production with Docker Compose**:
   ```yaml
   # docker-compose.yml
   version: '3.8'
   services:
     web:
       build: .
       ports:
         - "8000:8000"
       env_file:
         - .env
       depends_on:
         - db
     db:
       image: postgres:15
       environment:
         POSTGRES_DB: blood_management
         POSTGRES_USER: user
         POSTGRES_PASSWORD: password
   ```

### Environment Variables
- `SECRET_KEY`: Django secret key (generate securely)
- `DEBUG`: Set to `False` in production
- `DATABASE_URL`: Database connection string (PostgreSQL recommended)
- `ALLOWED_HOSTS`: Comma-separated list of allowed hosts

## Contributing Guidelines

1. **Fork the Repository**: Create a fork of the project
2. **Create Feature Branch**: `git checkout -b feature/your-feature-name`
3. **Code Standards**:
   - Follow PEP 8 Python style guide
   - Use meaningful variable and function names
   - Add docstrings to functions and classes
   - Write tests for new features
4. **Commit Messages**: Use clear, descriptive commit messages
5. **Pull Request**: Submit a PR with detailed description of changes
6. **Testing**: Ensure all tests pass before submitting
7. **Documentation**: Update README and docstrings as needed

### Development Setup for Contributors
```bash
git clone <your-fork-url>
cd blood-management-system
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py test  # Run tests
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

For more information or support, please contact the development team or create an issue in the repository.