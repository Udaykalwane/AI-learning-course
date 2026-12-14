from django.urls import path

from . import views

urlpatterns = [
    path("enquiry/", views.submit_inquiry, name="submit_inquiry"),
]