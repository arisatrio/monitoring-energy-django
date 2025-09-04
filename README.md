# Monitoring Energy Django Project

## Installation

### Prerequisites
- Python 3.10 or higher
- pip
- (Optional) Virtual environment tool (venv, virtualenv)
- Git (if cloning from repository)

### Steps

1. **Clone the repository**
   ```sh
   git clone https://github.com/arisatrio/monitoring-energy-django.git
   cd monitoring-energy-django/app_monitoring_energy
   ```

2. **Create and activate a virtual environment**
   ```sh
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```sh
   pip install -r requirements.txt
   ```

4. **Apply migrations**
   ```sh
   python manage.py migrate
   ```

5. **Create a superuser (optional, for admin access)**
   ```sh
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```sh
   python manage.py runserver
   ```

7. **Access the app**
   - Open your browser and go to: http://127.0.0.1:8000/

## Docker (optional)
If you want to run with Docker:

1. Build the image:
   ```sh
   docker build -t monitoring-energy .
   ```
2. Run the container:
   ```sh
   docker run -p 8000:8000 monitoring-energy
   ```

## Project Structure
- `app_monitoring_energy/` - Main Django project
- `dashboard/` - Dashboard app
- `manage_data/` - Data management app
- `static/` - Static files (CSS, JS, images)
- `templates/` - HTML templates

## Notes
- Make sure to configure your database and static files in `settings.py` as needed.
- For production, use proper settings for security and performance.

---

For more details, see Django documentation: https://docs.djangoproject.com/
