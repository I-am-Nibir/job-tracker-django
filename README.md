# Job Application Tracker (Module 17)

Django project practicing Forms, CRUD, Template Inheritance and Custom Middleware.

## Features
- Home dashboard: total applications + counts by status (Applied, Interview, Offer, Accepted, Rejected)
- `JobApplication` model: company, position, location, optional salary (Decimal), status choices, application date, deadline, notes, created/updated timestamps
- Full CRUD + detail page with delete confirmation
- ModelForm validations: company/position required, salary >= 0, deadline >= application date, notes <= 500 characters; errors shown below fields
- Template inheritance: `base.html`, `navbar.html`, `footer.html`, `home.html`, `jobs/list|create|update|delete|detail.html`; Bootstrap 5 + success messages
- `RequestLoggerMiddleware` logs time, method and path for every request (registered in `config/settings.py`)
- Navbar: Home / All Applications / Add Application
- URLs: `/`, `/jobs/`, `/jobs/add/`, `/jobs/<id>/`, `/jobs/<id>/edit/`, `/jobs/<id>/delete/`

## Setup
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo   # optional demo data
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Tests
```bash
python manage.py test jobs
```

## Screenshots
See the `screenshots/` folder (home dashboard, list, detail, create form with validation, delete confirmation, mobile).
