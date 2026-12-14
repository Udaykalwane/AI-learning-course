import logging
import threading

from django.conf import settings
from django.core.mail import send_mail
from django.db import connection

from .models import Lead

logger = logging.getLogger(__name__)


def send_lead_email(lead_id):
    """Email the owner about a new lead."""
    try:
        if not settings.LEAD_ALERT_EMAIL:
            return

        lead = Lead.objects.get(pk=lead_id)
        clean_name = " ".join(lead.name.split())  # no line breaks allowed in a subject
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

        send_mail(
            subject=f"New enquiry: {clean_name}",
            message=body,
            from_email=None,  # uses DEFAULT_FROM_EMAIL
            recipient_list=[settings.LEAD_ALERT_EMAIL],
        )
    except Exception:
        # A failed email must never break the website. The lead is already saved.
        logger.exception("Could not send the lead email for lead %s", lead_id)
    finally:
        # A background thread must close its own database connection
        connection.close()


def send_lead_email_in_background(lead_id):
    """Send in the background, so the visitor never waits for the email."""
    threading.Thread(target=send_lead_email, args=(lead_id,), daemon=True).start()