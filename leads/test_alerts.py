import json
from unittest.mock import Mock, patch

from django.test import TestCase, override_settings

from .models import Lead
from .alerts import send_lead_email


@override_settings(
    LEAD_ALERT_EMAIL="owner@example.com",
    BREVO_API_KEY="test-key",
    DEFAULT_FROM_EMAIL="verified@example.com",
    DEFAULT_FROM_NAME="AI Learning Course",
)
class BrevoLeadEmailTests(TestCase):
    def setUp(self):
        self.lead = Lead.objects.create(
            name="Test Student",
            whatsapp_number="+919876543210",
            email="student@example.com",
            city="Pune",
            experience_level="beginner",
            plan_interest="Starter",
            message="Please contact me.",
            consent=True,
            source="website",
        )

    @patch("leads.alerts.urlopen")
    def test_sends_owner_notification_through_brevo_https_api(self, mock_urlopen):
        response = Mock()
        response.status = 201
        response.__enter__ = Mock(return_value=response)
        response.__exit__ = Mock(return_value=False)
        mock_urlopen.return_value = response

        send_lead_email(self.lead.pk)

        mock_urlopen.assert_called_once()
        request = mock_urlopen.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.brevo.com/v3/smtp/email")
        self.assertEqual(request.get_header("Api-key"), "test-key")
        self.assertEqual(request.get_header("Content-type"), "application/json")
        payload = json.loads(request.data.decode("utf-8"))
        self.assertEqual(payload["sender"]["email"], "verified@example.com")
        self.assertEqual(payload["to"], [{"email": "owner@example.com"}])
        self.assertIn("Test Student", payload["textContent"])

    @override_settings(BREVO_API_KEY="")
    @patch("leads.alerts.urlopen")
    def test_does_not_call_brevo_when_api_key_is_missing(self, mock_urlopen):
        send_lead_email(self.lead.pk)
        mock_urlopen.assert_not_called()
