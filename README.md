# AI Learning Course

A Django website for presenting an AI video-creation course and collecting course enquiries.

## Features

- Course landing page with plans, curriculum, FAQs and sample videos.
- Enquiry form with phone-number validation and consent.
- Django admin for managing course content and leads.
- Optional email alerts for new enquiries.
- WhatsApp click-to-chat link.

## Tech stack

- Python and Django
- SQLite for local development; PostgreSQL can be configured for production.
- Tailwind CSS CDN and project CSS
- Optional Redis cache and SMTP email

## Run locally (Windows PowerShell)

1. Install a supported Python version and Git.
2. Clone the repository and open its folder:

   ```powershell
   git clone https://github.com/Udaykalwane/AI-learning-course.git
   cd AI-learning-course
   ```

3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies and create your local environment file:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   Copy-Item .env.example .env
   ```

5. Open `.env` and replace `SECRET_KEY` with a private random value. Keep `DEBUG=True` only on your own computer.

6. Apply migrations, create an admin account and start the server:

   ```powershell
   python manage.py check
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

7. Visit `http://127.0.0.1:8000/` and `http://127.0.0.1:8000/admin/`.

## Optional sample content

Review `main/seed.py` before running it. It contains example course plans, prices and marketing copy. Run it only if those examples are appropriate for your project:

```powershell
python main/seed.py
```

## Tests

Run the automated tests with:

```powershell
python manage.py test
```

## Production configuration

Set environment variables in your hosting provider; do not upload a real `.env` file.

Required:
- `SECRET_KEY`: a long, private Django secret.
- `DEBUG=False`.
- `ALLOWED_HOSTS`: comma-separated production hostnames.
- `CSRF_TRUSTED_ORIGINS`: full HTTPS origins, comma-separated, when required by your domain/proxy.

Recommended:
- `DATABASE_URL`: managed PostgreSQL connection string.
- `REDIS_URL`: shared Redis cache for rate limits across multiple workers.
- Email settings for enquiry notifications.
- `SECURE_SSL_REDIRECT=True` only after HTTPS is active.

Build static files during deployment:

```bash
python manage.py collectstatic --noinput
python manage.py migrate
gunicorn config.wsgi:application
```

The included `Procfile` gives platforms that support it the Gunicorn start command. Uploaded media needs persistent or object storage on hosts with ephemeral filesystems.

## Before launch

- Replace all unfinished policy-page placeholders with accurate business, privacy, contact and refund information.
- Confirm course prices, claims, contact details and seed content.
- Configure HTTPS, database backups, email and persistent media storage.
- Review the Django deployment checklist: https://docs.djangoproject.com/en/stable/howto/deployment/checklist/
- Tailwind's Play CDN is intended for development; compile Tailwind assets for production: https://tailwindcss.com/docs/installation

## Project status

This repository is a work in progress. WhatsApp message sending is not implemented as an automated API integration; the current site provides a click-to-chat path. Automated tests and deployment checks must pass in the target environment before launch.
