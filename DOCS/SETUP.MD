# Local setup

These steps help you run the current Django project on Windows. The repository does not include a dependency file yet, so install the packages directly for now.

## 1. Create a Python environment

Use Python 3.14, which is the version in the current development environment:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install Django djangorestframework python-dotenv
```

If PowerShell blocks activation, use the Python executable directly instead:

```powershell
.\.venv\Scripts\python.exe -m pip install Django djangorestframework python-dotenv
```

## 2. Add local settings

Create a file named `.env` in the project root. Do not commit this file.

```text
SECRET_KEY=replace-with-a-private-local-value
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
admin_url=admin/
```

These names match the current Django settings. Use a private, stronger secret key for any shared or hosted environment.

## 3. Prepare the local database

From the project root, run:

```powershell
python manage.py check
python manage.py migrate
```

The current project uses SQLite in `db.sqlite3`. There are no marketplace models or pages yet.

## 4. Start the project

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/admin/` to see the Django admin. The current URL setup only includes the admin; the COREXchange pages and API routes still need to be built.

To create an admin login, run:

```powershell
python manage.py createsuperuser
```

## Current limits

- The project has no dependency lock or `requirements.txt` file yet.
- SQLite is for local development, not a shared production deployment.
- Django REST Framework is not enabled in the project settings, and there are no API endpoints yet.
- No AWS service is configured. See [AWS.MD](../AWS.MD) for the future deployment plan.
