# Complaint Management System

A Django-based web application for managing complaints from Students, Faculty, and Staff. Features role-based access, language preferences, anonymous complaint handling for admins, and dynamic translation of complaint text for admin views.

## Setup Instructions

### Prerequisites
- Python 3.9+
- Virtual Environment

### Installation

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

2. Install the required dependencies:
   ```bash
   pip install django django-crispy-forms crispy-bootstrap5 deep-translator pillow
   ```

3. Run migrations to create the database:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. Create a superuser (Admin):
   ```bash
   python manage.py createsuperuser
   # Follow the prompts to enter username, email, and password.
   # Note: Since we have a custom user model, you may also need to log in and set the user's role to 'Admin' from the Django admin panel or default is 'Student'.
   ```

5. Run the development server:
   ```bash
   python manage.py runserver
   ```

### Features implemented:
- Secure User Authentication and Registration.
- Role-based Access Control (Admin vs. others).
- Multilingual support using Django `i18n`.
- Admin Anonymous Dashboard with dynamic translation via `deep-translator`.
- Search, Filter, and Statistics functionality.
- Bootstrap 5 integration with responsive Sidebar UI.
