from django.test import TestCase
from django.urls import reverse

from .models import FAQ, Module, Plan


class HomePageTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "AI Video Generator Course")

    def test_active_course_content_is_in_context(self):
        plan = Plan.objects.create(name="Starter", price="999", features="Lessons")
        module = Module.objects.create(title="Getting Started")
        faq = FAQ.objects.create(question="Is this beginner friendly?", answer="Yes.")

        response = self.client.get(reverse("home"))

        self.assertIn(plan, response.context["plans"])
        self.assertIn(module, response.context["modules"])
        self.assertIn(faq, response.context["faqs"])

    def test_inactive_plan_is_not_shown(self):
        Plan.objects.create(
            name="Hidden plan",
            price="999",
            features="Lessons",
            is_active=False,
        )
        response = self.client.get(reverse("home"))
        self.assertNotContains(response, "Hidden plan")

    def test_thank_you_page_loads_without_session_name(self):
        response = self.client.get(reverse("thank_you"))
        self.assertEqual(response.status_code, 200)
