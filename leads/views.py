from django.core.cache import cache
from django.shortcuts import redirect, render

from main.views import home_context

from .forms import LeadForm

from .alerts import send_lead_email_in_background

MAX_SUBMISSIONS_PER_HOUR = 5


def too_many_submissions(request):
    """Stop one visitor from sending the form again and again."""
    # Note: when the site is online behind a server, we will improve how we read the visitor's address.
    ip = request.META.get("REMOTE_ADDR", "unknown")
    key = f"lead-form-{ip}"
    count = cache.get(key, 0)
    if count >= MAX_SUBMISSIONS_PER_HOUR:
        return True
    cache.set(key, count + 1, 60 * 60)
    return False


def submit_inquiry(request):
    # Someone opened this address directly, so send them to the home page
    if request.method != "POST":
        return redirect("home")

    # Spam bots fill the hidden field. Pretend all is fine, but save nothing.
    if request.POST.get("website"):
        return redirect("thank_you")

    if too_many_submissions(request):
        form = LeadForm(request.POST)
        form.is_valid()
        form.add_error(None, "You have sent too many enquiries. Please try again later.")
        return render(request, "home.html", home_context(form), status=429)

    form = LeadForm(request.POST)
    if not form.is_valid():
        # Show the home page again, with the red error messages under the fields
        return render(request, "home.html", home_context(form))

    lead = form.save()
    request.session["lead_name"] = lead.name

    send_lead_email_in_background(lead.id)

    # NEXT STEP: the WhatsApp messages will be sent from here.

    return redirect("thank_you")