# AI Learning Course

A Django-based course landing page for an AI video-creation learning project. It showcases a responsive marketing website, enquiry workflow, admin-managed content, and email API integration.

<p align="center">
  <a href="https://ai-learning-course-udaykalwane.onrender.com"><strong>Live Demo</strong></a>
  ·
  <a href="https://github.com/Udaykalwane/AI-learning-course"><strong>Source Code</strong></a>
</p>

## Preview

| Homepage | Curriculum |
|---|---|
| ![Homepage](homepage.webp.png) | ![Curriculum](curriculum.webp.png) |

![Enquiry form](enquiry-form.webp.png)

## Key Features

- Responsive course landing page and course information sections.
- Enquiry form with server-side validation.
- Django models and Admin interface for managing course content and enquiries.
- Optional transactional email notifications through the Brevo HTTPS API.
- WhatsApp click-to-chat contact link.
- Automated Django checks and tests through GitHub Actions.

## Technology Stack

| Layer | Tools |
|---|---|
| Backend | Python, Django |
| Frontend | Django Templates, HTML, Tailwind CSS, custom CSS |
| Database | SQLite for local development; PostgreSQL supported through `DATABASE_URL` |
| Forms | Django Forms, phonenumbers |
| Static assets | WhiteNoise |
| Email | Brevo API |
| Automation | GitHub Actions |

## Run Locally

**Requirements:** Python 3.12 or a compatible version supported by the dependencies, and Git.

```powershell
git clone https://github.com/Udaykalwane/AI-learning-course.git
cd AI-learning-course
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Set a private `SECRET_KEY` in `.env`. Keep `DEBUG=True` only for local development. Brevo settings are optional for local use. Never commit real credentials or the `.env` file.

```powershell
python manage.py check
python manage.py migrate
python manage.py runserver
```

Open **http://127.0.0.1:8000/** for local development. The [live demo](https://ai-learning-course-udaykalwane.onrender.com) is the public showcase.

To create an admin account:

```powershell
python manage.py createsuperuser
```

## Tests

```powershell
python manage.py test --verbosity 2
```

GitHub Actions also runs the Django checks and test suite on pushes and pull requests.

## Project Structure

```text
config/       Django project configuration
leads/        Enquiry forms, lead data and notifications
main/         Course pages, content models and views
templates/    Django HTML templates
static/       Frontend assets
.github/      GitHub Actions workflow
```

## Demo Notes

- This is a portfolio demonstration, not a claim of an operating training business.
- Course content and related sections depend on entries configured in Django Admin.
- Email notifications require valid Brevo credentials and a verified sender; the form can save enquiries without email delivery being configured.
- WhatsApp uses a click-to-chat link; automated WhatsApp messaging is not implemented.
- Online payments are not implemented.

## Skills Demonstrated

Django application structure, database-backed content management, form validation, third-party API integration, environment-based configuration, static-file serving, automated testing, and GitHub Actions.

## Author

**Uday Kalwane** · [GitHub](https://github.com/Udaykalwane)
