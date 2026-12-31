from django.core.cache import cache
from django.shortcuts import redirect, render

from main.views import home_context

from .forms import LeadForm
from .alerts import send_lead_email_in_background

MAX_SUBMISSIONS_PER_HOUR = 5
SUBMISSION_WINDOW_SECONDS = 60 * 60


def _submission_cache_key(request):
    """Return the rate-limit key for this visitor."""
    ip = request.META.get("REMOTE_ADDR", "unknown")
    return f"lead-form-{ip}"


def too_many_submissions(request):
    """Check the visitor's limit without consuming a submission."""
    count = cache.get(_submission_cache_key(request), 0)
    return count >= MAX_SUBMISSIONS_PER_HOUR


def record_submission(request):
    """Count an accepted enquiry, recovering if the cache key expires mid-update."""
    key = _submission_cache_key(request)
    if cache.add(key, 1, SUBMISSION_WINDOW_SECONDS):
        return

    try:
        cache.incr(key)
    except ValueError:
        # The key may expire between cache.add() and cache.incr().
        # Recreate it so this accepted submission is still counted.
        cache.add(key, 1, SUBMISSION_WINDOW_SECONDS)


def submit_inquiry(request):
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
        # Invalid forms do not consume the visitor's submission allowance.
        return render(request, "home.html", home_context(form))

    lead = form.save()
    record_submission(request)
    request.session["lead_name"] = lead.name
    send_lead_email_in_background(lead.id)

    return redirect("thank_you")
