from django.db import models


class Lead(models.Model):
    """One person who filled the inquiry form."""

    EXPERIENCE_CHOICES = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("professional", "Professional"),
    ]

    STATUS_CHOICES = [
        ("new", "New"),
        ("contacted", "Contacted"),
        ("follow_up", "Follow-up"),
        ("converted", "Converted"),
        ("lost", "Lost"),
    ]

    name = models.CharField(max_length=100)
    whatsapp_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    experience_level = models.CharField(
        max_length=20, choices=EXPERIENCE_CHOICES, default="beginner"
    )
    plan_interest = models.CharField(max_length=100, blank=True)
    message = models.TextField(blank=True)
    consent = models.BooleanField(default=False)
    source = models.CharField(max_length=100, blank=True)  # which ad or post sent them
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")
    notes = models.TextField(blank=True)  # your own follow-up notes
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.whatsapp_number})"


class MessageLog(models.Model):
    """A record of every WhatsApp message we tried to send."""

    TYPE_CHOICES = [
        ("customer", "To customer"),
        ("owner", "To owner"),
    ]

    STATUS_CHOICES = [
        ("sent", "Sent"),
        ("failed", "Failed"),
    ]

    lead = models.ForeignKey(
        Lead, on_delete=models.CASCADE, related_name="message_logs"
    )
    message_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    response = models.TextField(blank=True)  # what WhatsApp answered
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.lead.name} - {self.message_type} - {self.status}"