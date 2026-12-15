# AI Learning Course Website

A Django-based course website built to present an AI video-creation course and collect student enquiries. This project demonstrates a practical Python/Django application with database-backed content, form validation, an admin interface, and automated tests.

## Live Demo

[Open AI Learning Course website](https://ai-learning-course-udaykalwane.onrender.com)

## Source Code

[View this project on GitHub](https://github.com/Udaykalwane/AI-learning-course)

![Django CI](https://github.com/Udaykalwane/AI-learning-course/actions/workflows/django.yml/badge.svg)

## Features

- **Course landing page:** displays course plans, curriculum modules, FAQs, testimonials, and sample videos.
- **Enquiry form:** collects prospective student details, validates email and phone input, and requires contact consent.
- **Database-backed content:** course plans and page content are managed through Django models.
- **Admin dashboard:** Django Admin can be used to manage course content and enquiry records.
- **Lead notifications:** optional email alerts can notify the site owner about new enquiries.
- **WhatsApp contact:** provides a click-to-chat path for follow-up.
- **Automated checks:** GitHub Actions runs Django system checks and the test suite on pushes and pull requests.

## Screenshots

### Homepage
![AI Video Academy homepage](homepage.webp.png)

### Course curriculum
![Course curriculum](curriculum.webp.png)

### Enquiry form
![Student enquiry form](enquiry-form.webp.png)

## Tech stack

| Area | Technology |
|---|---|
| Backend | Python, Django |
| Database | SQLite for local development; PostgreSQL supported through `DATABASE_URL` |
| Frontend | Django Templates, HTML, Tailwind CSS, custom CSS |
| Forms | Django Forms, phonenumbers |
| Static files | WhiteNoise |
| Configuration | Environment variables, python-dotenv |
| CI | GitHub Actions |

## Run locally

### Requirements

- Python 3.12 or a compatible version supported by the dependencies
- Git

### Windows PowerShell

1. Clone the repository:

   ```powershell
   git clone https://github.com/Udaykalwane/AI-learning-course.git
   cd AI-learning-course
   ```

2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies and create your local environment file:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   Copy-Item .env.example .env
   ```

4. Open `.env`. For local development, keep `DEBUG=True` and set a private `SECRET_KEY`. Never commit your real `.env` file.

5. Run checks, apply migrations, and start the development server:

   ```powershell
   python manage.py check
   python manage.py migrate
   python manage.py runserver
   ```

6. For local testing on the computer running Django:
   - Website: http://127.0.0.1:8000/
   - Admin dashboard: http://127.0.0.1:8000/admin/

   These local addresses are not public links. The admin dashboard is for the project owner and requires a Django staff/superuser account. To view the project online, use the [public AI Learning Course demo](https://ai-learning-course-udaykalwane.onrender.com).

   Create a local admin account when needed with `python manage.py createsuperuser`.

## Run tests

```powershell
python manage.py test --verbosity 2
```

The same Django check and test commands are run by the GitHub Actions workflow.

## Project structure

```text
config/       Django project settings and URL configuration
leads/        Enquiry form, lead model, validation and notifications
main/         Course content models, views and page routes
templates/    Django HTML templates
static/       CSS and frontend assets
.github/      GitHub Actions workflow
```

## Current scope and limitations

- This project has a public Render deployment for demonstration. Availability may vary during hosting restarts or maintenance.
- Enquiry email alerts are optional and require SMTP environment variables.
- WhatsApp is currently a click-to-chat flow; automated WhatsApp API messaging is not implemented.
- Payment processing is not implemented.
- Before public use, review the policy pages and replace any sample business, course, pricing, or legal information with accurate details.
- The Tailwind Play CDN is convenient during development; a compiled Tailwind build would be preferable for a production deployment.

## What this project demonstrates

- Structuring a Django project into reusable apps.
- Defining database models and using Django Admin.
- Building and validating forms.
- Managing configuration through environment variables.
- Handling static files with WhiteNoise.
- Writing Django tests and running them automatically with GitHub Actions.

## Author

**Uday Kalwane**

GitHub: https://github.com/Udaykalwane
