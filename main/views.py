from django.shortcuts import render

from leads.forms import LeadForm

from .models import FAQ, Module, Plan, SampleVideo, Testimonial


def home_context(form):
    """Everything the home page needs. It is also used when the form has an error."""
    return {
        "plans": Plan.objects.filter(is_active=True),
        "modules": Module.objects.filter(is_active=True),
        "faqs": FAQ.objects.filter(is_active=True),
        "testimonials": Testimonial.objects.filter(is_active=True),
        "videos": SampleVideo.objects.filter(is_active=True),
        "form": form,
    }


def home(request):
    """The main selling page."""
    # Remember where the visitor came from, for example /?utm_source=instagram
    utm = request.GET.get("utm_source")
    if utm:
        request.session["utm_source"] = utm[:100]

    form = LeadForm(
        initial={
            "plan_interest": request.GET.get("plan", ""),  # filled when they click a plan
            "source": request.session.get("utm_source", ""),
        }
    )
    return render(request, "home.html", home_context(form))


def thank_you(request):
    """Shown after the form is sent."""
    return render(request, "thank_you.html", {"name": request.session.get("lead_name", "")})