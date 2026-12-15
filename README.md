# AI Learning Course Website

A Django-powered landing page for an AI video-creation course. The project demonstrates a structured Django application with enquiry handling, admin-managed course content, input validation, email notifications through the Brevo HTTPS API, and automated checks.

## Live Demo

**[Visit the AI Learning Course website](https://ai-learning-course-udaykalwane.onrender.com)**

## Screenshots

### Homepage
![AI Learning Course homepage](homepage.webp.png)

### Course curriculum
![Course curriculum](curriculum.webp.png)

### Enquiry form
![Student enquiry form](enquiry-form.webp.png)

## Features

- **Responsive course landing page** presenting the course and its learning outcomes.
- **Enquiry form** with server-side validation for visitor details and contact consent.
- **Admin-managed content** for curriculum modules, plans, FAQs, testimonials, and sample videos.
- **Lead management** through Django models and the Django Admin interface.
- **Email notifications** sent through the Brevo transactional email HTTPS API when configured.
- **WhatsApp follow-up link** for contacting the course team.
- **Automated checks** through GitHub Actions for Django checks and tests.

## Tech Stack

| Area | Technology |
|---|---|
| Backend | Python, Django |
| Database | SQLite for local development; PostgreSQL supported through `DATABASE_URL` |
| Frontend | Django Templates, HTML, Tailwind CSS, custom CSS |
| Forms | Django Forms, phonenumbers |
| Static files | WhiteNoise |
| Configuration | Environment variables, python-dotenv |
| Email notifications | Brevo API over HTTPS |
| CI | GitHub Actions |

## Run Locally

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

4. Open `.env` and set a private `SECRET_KEY`. Keep `DEBUG=True` for local development. Brevo email notifications are optional; add the relevant Brevo settings only if you want to test them. Never commit your real `.env` file.

5. Apply migrations and start the development server:

   ```powershell
   python manage.py check
   python manage.py migrate
   python manage.py runserver
   ```

6. Open **http://127.0.0.1:8000/** in your browser. This is the local development address; recruiters and other visitors should use the [public demo](https://ai-learning-course-udaykalwane.onrender.com).

To access Django Admin locally, create a staff account with:

```powershell
python manage.py createsuperuser
```

Then open **http://127.0.0.1:8000/admin/**.

## Run Tests

```powershell
python manage.py test --verbosity 2
```

GitHub Actions also runs the Django system check and test suite on pushes and pull requests.

## Project Structure

```text
config/       Django project settings and URL configuration
leads/        Enquiry form, lead model, validation and email notifications
main/         Course content models, views and page routes
templates/    Django HTML templates
static/       CSS and frontend assets
.github/      GitHub Actions workflow
```

## Notes and Limitations

- The public site is a portfolio/demo deployment. Free hosting may pause or restart the service.
- Curriculum, plans, FAQs, testimonials, and sample videos are managed through Django Admin. Sections without published entries show an empty-state message.
- Email notifications require a Brevo API key, a verified sender address, and the recipient email to be configured in environment variables. The enquiry form can still save a lead when email notifications are not configured.
- WhatsApp follow-up uses a click-to-chat link; automated WhatsApp API messaging is not implemented.
- Online payment processing is not implemented.

## What This Project Demonstrates

- Organizing a Django project into reusable applications.
- Designing database models and managing content through Django Admin.
- Building and validating user-submitted forms.
- Integrating a third-party email API over HTTPS.
- Managing configuration with environment variables.
- Serving static assets with WhiteNoise.
- Writing automated tests and using GitHub Actions.

## Author

**Uday Kalwane**

[GitHub Profile](https://github.com/Udaykalwane)
