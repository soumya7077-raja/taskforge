# TaskForge — Django To-Do Application

## Setup (Windows / Mac / Linux)

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run migrations
python manage.py makemigrations
python manage.py migrate

# 4. Create an admin account
python manage.py createsuperuser

# 5. Run the server
python manage.py runserver
```

Visit http://127.0.0.1:8000/ to use the app, and http://127.0.0.1:8000/admin/ for the admin panel.

## What's included
- Custom user model with profile (accounts app)
- Task CRUD with priority, status, category, due date, search & filters (tasks app)
- Dashboard with live stats and progress bar (dashboard app)
- REST API for tasks/categories at /api/ (DRF, session-authenticated)
- Bootstrap 5 UI, responsive, no external build step needed
