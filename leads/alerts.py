import json
import logging
import threading
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from django.conf import settings
from django.db import connection

from .models import Lead

logger = logging.getLogger(__name__)

BREVO_EMAIL_URL = "https://api.brevo.com/v3/smtp/email"


def send_lead_email(lead_id):
    """Notify the site owner about a new lead using Brevo's HTTPS API."""
    try:
        if not settings.LEAD_ALERT_EMAIL:
            return

        api_key = getattr(settings, "BREVO_API_KEY", "")
        sender_email = settings.DEFAULT_FROM_EMAIL
        if not api_key or not sender_email:
            logger.error("Brevo email is not configured; lead %s was saved without an email alert.", lead_id)
            return

        lead = Lead.objects.get(pk=lead_id)
        clean_name = " ".join(lead.name.split())
        whatsapp_digits = "".join(ch for ch in lead.whatsapp_number if ch.isdigit())

        body = (
            "New enquiry on your website\n\n"
            f"Name: {clean_name}\n"
            f"WhatsApp: {lead.whatsapp_number}\n"
            f"Open WhatsApp chat: https://wa.me/{whatsapp_digits}\n"
            f"Email: {lead.email or '-'}\n"
            f"City: {lead.city or '-'}\n"
            f"Experience: {lead.get_experience_level_display()}\n"
            f"Plan: {lead.plan_interest or '-'}\n"
            f"Came from: {lead.source or '-'}\n\n"
            f"Question:\n{lead.message or '-'}\n"
        )
        payload = {
            "sender": {
                "name": getattr(settings, "DEFAULT_FROM_NAME", "AI Learning Course"),
                "email": sender_email,
            },
            "to": [{"email": settings.LEAD_ALERT_EMAIL}],
            "subject": f"New enquiry: {clean_name}",
            "textContent": body,
        }
        request = Request(
            BREVO_EMAIL_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "accept": "application/json",
                "api-key": api_key,
                "content-type": "application/json",
            },
            method="POST",
        )
        with urlopen(request, timeout=15) as response:
            if response.status not in (200, 201, 202):
                raise RuntimeError(f"Brevo returned unexpected HTTP status {response.status}.")
            logger.info("Brevo accepted the lead notification for lead %s.", lead_id)
    except HTTPError as exc:
        response_body = exc.read(1000).decode("utf-8", errors="replace")
        logger.error(
            "Brevo rejected the lead notification for lead %s (HTTP %s): %s",
            lead_id,
            exc.code,
            response_body,
        )
    except (URLError, TimeoutError, OSError):
        logger.exception("Could not connect to Brevo for lead %s.", lead_id)
    except Exception:
        # Email failures must never break the enquiry flow; the lead is already saved.
        logger.exception("Could not send the lead email for lead %s", lead_id)
    finally:
        # A background thread must close its own database connection.
        connection.close()


def send_lead_email_in_background(lead_id):
    """Send in the background, so the visitor never waits for the email."""
    threading.Thread(target=send_lead_email, args=(lead_id,), daemon=True).start()
