import phonenumbers
from django import forms

from main.models import Plan

from .models import Lead

# Which country do we assume when someone types a number without a country code?
# "IN" = India. Change it if your students are elsewhere (for example "US" or "GB").
PHONE_REGION = "IN"

INPUT_CLASSES = (
    "w-full rounded-xl border border-white/10 bg-slate-950 px-4 py-3 "
    "text-slate-100 placeholder-slate-500 focus:border-violet-500 focus:outline-none"
)


class LeadForm(forms.ModelForm):
    plan_interest = forms.ChoiceField(required=False, label="Plan you are interested in")

    consent = forms.BooleanField(
        required=True,
        label="I agree to be contacted on WhatsApp, phone or email about this course.",
        error_messages={"required": "Please tick this box so we can contact you."},
    )

    # A hidden trap for spam bots. Real people never see it or fill it.
    website = forms.CharField(required=False)

    class Meta:
        model = Lead
        fields = [
            "name",
            "whatsapp_number",
            "email",
            "city",
            "experience_level",
            "plan_interest",
            "message",
            "source",
            "consent",
        ]
        labels = {
            "name": "Full name",
            "whatsapp_number": "WhatsApp number",
            "email": "Email",
            "city": "City",
            "experience_level": "Your experience level",
            "message": "Your question",
        }
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your full name"}),
            "whatsapp_number": forms.TextInput(
                attrs={"placeholder": "e.g. +91 98765 43210", "inputmode": "tel"}
            ),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com (optional)"}),
            "city": forms.TextInput(attrs={"placeholder": "Your city (optional)"}),
            "message": forms.Textarea(
                attrs={"rows": 3, "placeholder": "Any question? (optional)"}
            ),
            "source": forms.HiddenInput(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Use database plans when configured; otherwise keep the demo pricing choices selectable.
        plans = list(Plan.objects.filter(is_active=True))
        plan_choices = (
            [(plan.name, plan.name) for plan in plans]
            if plans
            else [
                ("Starter Demo", "Starter Demo"),
                ("Creator Demo", "Creator Demo"),
                ("Portfolio Demo", "Portfolio Demo"),
            ]
        )
        self.fields["plan_interest"].choices = [("", "Not sure yet")] + plan_choices

        # Give every normal field the same dark design
        for name, field in self.fields.items():
            if name not in ("consent", "website", "source"):
                field.widget.attrs["class"] = INPUT_CLASSES

        self.fields["consent"].widget.attrs["class"] = "mt-1 h-4 w-4 shrink-0 accent-violet-600"
        self.fields["website"].widget.attrs.update({"tabindex": "-1", "autocomplete": "off"})

    def clean_whatsapp_number(self):
        """Check the number and save it in one standard format, like +919876543210."""
        raw = self.cleaned_data["whatsapp_number"].strip()
        try:
            number = phonenumbers.parse(raw, PHONE_REGION)
        except phonenumbers.NumberParseException:
            raise forms.ValidationError("Please enter a valid WhatsApp number.")

        if not phonenumbers.is_valid_number(number):
            raise forms.ValidationError(
                "This number does not look right. Please include the country code, "
                "for example +91 98765 43210."
            )

        return phonenumbers.format_number(number, phonenumbers.PhoneNumberFormat.E164)