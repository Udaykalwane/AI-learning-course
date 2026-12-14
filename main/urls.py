from django.urls import path
from django.views.generic import TemplateView

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("thank-you/", views.thank_you, name="thank_you"),
    path("privacy-policy/", TemplateView.as_view(template_name="privacy.html"), name="privacy"),
    path("terms/", TemplateView.as_view(template_name="terms.html"), name="terms"),
    path("refund-policy/", TemplateView.as_view(template_name="refund.html"), name="refund"),
]