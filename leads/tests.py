from unittest.mock import patch

from django.core.cache import cache
from django.test import TestCase
from django.urls import reverse

from main.models import Plan

from .forms import LeadForm
from .models import Lead


class LeadFormTests(TestCase):
    def setUp(self):
        self.plan = Plan.objects.create(
            name="Starter",
            price="999",
            features="Recorded lessons",
        )

    def valid_form_data(self, **overrides):
        data = {
            "name": "Test Student",
            "whatsapp_number": "+919876543210",
            "email": "student@example.com",
            "city": "Pune",
            "experience_level": "beginner",
            "plan_interest": self.plan.name,
            "message": "Please share course details.",
            "source": "test",
            "consent": "on",
            "website": "",
        }
        data.update(overrides)
        return data

    def test_valid_form_normalizes_phone_number(self):
        form = LeadForm(data=self.valid_form_data())
        self.assertTrue(form.is_valid(), form.errors.as_json())
        self.assertEqual(form.cleaned_data["whatsapp_number"], "+919876543210")

    def test_invalid_phone_number_is_rejected(self):
        form = LeadForm(data=self.valid_form_data(whatsapp_number="123"))
        self.assertFalse(form.is_valid())
        self.assertIn("whatsapp_number", form.errors)

    def test_consent_is_required(self):
        form = LeadForm(data=self.valid_form_data(consent=""))
        self.assertFalse(form.is_valid())
        self.assertIn("consent", form.errors)

    def test_unknown_plan_is_rejected(self):
        form = LeadForm(data=self.valid_form_data(plan_interest="Not a real plan"))
        self.assertFalse(form.is_valid())
        self.assertIn("plan_interest", form.errors)

    def test_demo_plan_choices_are_available_when_no_active_database_plans_exist(self):
        Plan.objects.all().delete()
        form = LeadForm(initial={"plan_interest": "Starter Demo"})

        choices = list(form.fields["plan_interest"].choices)
        self.assertIn(("Starter Demo", "Starter Demo"), choices)
        self.assertIn(("Creator Demo", "Creator Demo"), choices)
        self.assertIn(("Portfolio Demo", "Portfolio Demo"), choices)
        self.assertEqual(form["plan_interest"].value(), "Starter Demo")


class LeadSubmissionViewTests(TestCase):
    def setUp(self):
        cache.clear()
        Plan.objects.create(name="Starter", price="999", features="Recorded lessons")

    def valid_submission_data(self):
        return {
            "name": "Test Student",
            "whatsapp_number": "+919876543210",
            "email": "",
            "city": "",
            "experience_level": "beginner",
            "plan_interest": "Starter",
            "message": "",
            "source": "",
            "consent": "on",
            "website": "",
        }

    @patch("leads.views.send_lead_email_in_background")
    def test_valid_enquiry_creates_lead_and_redirects(self, send_email):
        response = self.client.post(
            reverse("submit_inquiry"),
            self.valid_submission_data(),
        )
        self.assertRedirects(response, reverse("thank_you"))
        self.assertEqual(Lead.objects.count(), 1)
        self.assertEqual(Lead.objects.get().name, "Test Student")
        send_email.assert_called_once()

    def test_honeypot_submission_is_not_saved(self):
        response = self.client.post(
            reverse("submit_inquiry"),
            {"website": "bot-filled-this"},
        )
        self.assertRedirects(response, reverse("thank_you"))
        self.assertEqual(Lead.objects.count(), 0)

    def test_invalid_enquiry_is_not_saved(self):
        response = self.client.post(
            reverse("submit_inquiry"),
            {"name": "Test Student", "whatsapp_number": "123", "consent": "on"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Lead.objects.count(), 0)

    @patch("leads.views.send_lead_email_in_background")
    def test_invalid_submissions_do_not_consume_rate_limit(self, send_email):
        for _ in range(5):
            response = self.client.post(
                reverse("submit_inquiry"),
                {"name": "Test Student", "whatsapp_number": "123", "consent": "on"},
            )
            self.assertEqual(response.status_code, 200)

        response = self.client.post(
            reverse("submit_inquiry"),
            self.valid_submission_data(),
        )

        self.assertRedirects(response, reverse("thank_you"))
        self.assertEqual(Lead.objects.count(), 1)
        send_email.assert_called_once()

    @patch("leads.views.send_lead_email_in_background")
    def test_rate_limit_blocks_sixth_valid_enquiry(self, send_email):
        for _ in range(5):
            response = self.client.post(
                reverse("submit_inquiry"),
                self.valid_submission_data(),
            )
            self.assertRedirects(response, reverse("thank_you"))

        response = self.client.post(
            reverse("submit_inquiry"),
            self.valid_submission_data(),
        )

        self.assertEqual(response.status_code, 429)
        self.assertEqual(Lead.objects.count(), 5)
        self.assertEqual(send_email.call_count, 5)
