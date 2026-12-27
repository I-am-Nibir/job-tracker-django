<div align="center">

# 🧭 Job Tracker Django

**Django forms, CRUD, template inheritance, and custom middleware in practice.**

[![Django](https://img.shields.io/badge/Django-5-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/) [![License](https://img.shields.io/badge/License-GPL%203.0-blue)](LICENSE)

</div>

## Overview

A focused Django project for tracking job applications while practicing forms, model validation, template inheritance, messages, and request logging middleware.

## Features

* Dashboard with totals and counts by status.
* Full create, read, update, and delete flow.
* Validation for salary, dates, and note length.
* Bootstrap interface with success messages.
* Request logger middleware for time, method, and path.
* Tests for the jobs app.

## Built With

Python, Django, SQLite, and Bootstrap.

## Run Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
python manage.py seed_demo
```

## Notes

* The seed command creates optional demo data.
* Run tests with python manage.py test jobs.

## License

This project is licensed under the GNU General Public License version 3. See [LICENSE](LICENSE) for the full text.
