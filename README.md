# Fee Management DRF

A Fee Management system developed using Django and Django REST Framework (DRF). This project provides a comprehensive set of RESTful APIs to manage academics, student records, fee structures, payments, reports, and notifications.

## Features

- **Authentication & Authorization**: JWT-based authentication with functionalities for user registration, login, profile management, and password reset.
- **Academics Management**: Manage classes, sections, and subjects.
- **Student & Fee Management**: Manage student profiles, configure fee structures, generate fees, and process payments. Includes a student dashboard.
- **Reports**: Generate overall, monthly, student-specific, and class-specific reports.
- **Notifications**: Send and track notifications, mark them as read.

## Prerequisites

- Python 3.8+
- Django 5.2.12
- Django REST Framework
- djangorestframework-simplejwt

## Setup & Installation

Follow these steps to set up the project locally:

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd fee_management_drf
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply database migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (optional but recommended for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```
   The application will be accessible at `http://localhost:8000/`.

## API Endpoints

### Accounts (`/api/accounts/`)
- `POST /register/` - Register a new user
- `POST /login/` - Login and obtain JWT tokens
- `POST /token/refresh/` - Refresh JWT token
- `POST /logout/` - Logout and blacklist token
- `GET/PUT /profile/` - Manage user profile
- `POST /change-password/` - Change password
- `POST /forget-password/` - Request password reset
- `POST /reset-password/<uidb64>/<token>/` - Complete password reset

### Academics (`/api/academics/`)
- `GET/POST /classes/` - Manage academic classes
- `GET/POST /sections/` - Manage sections
- `GET/POST /subjects/` - Manage subjects

### Fees (`/api/fees/`)
- `GET/POST /students/` - Manage students
- `GET/POST /fee-structures/` - Define and manage fee structures
- `POST /generate-fee/` - Generate fee for students
- `POST /payment/` - Process fee payments
- `GET /dashboard/` - View the student dashboard/summary

### Reports (`/api/reports/`)
- `GET /overall/` - Overall fee and collection report
- `GET /monthly/` - Monthly collection report
- `GET /class/<class_id>/` - Class-specific report
- `GET /student/<student_id>/` - Student-specific report

### Notifications (`/api/notifications/`)
- `GET /` - List all notifications
- `POST /read/<notification_id>/` - Mark a specific notification as read

## Project Structure

- `accounts/`: Handles users and authentication.
- `academics/`: Manages core academic entities (Classes, Sections, Subjects).
- `fees/`: The core module for fee structures, invoices, and payments.
- `reports/`: Generates various financial and academic reports.
- `notifications/`: Handles user notifications and alerts.
- `fee_management/`: Project configuration and root URL routing.

## Testing

To run the built-in test suite, use the following command:

```bash
python manage.py test
```

## Technologies Used

- **Framework**: Django & Django REST Framework
- **Database**: SQLite (default configuration)
- **Authentication**: JWT (Simple JWT)
