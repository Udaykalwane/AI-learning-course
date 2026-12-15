from django.shortcuts import render

from leads.forms import LeadForm

from .models import FAQ, Module, Plan, SampleVideo, Testimonial


# Fallback content keeps the public portfolio demo complete even when its
# database has not been populated through Django Admin. These are examples,
# not claims about a live course, real enrolments, or actual pricing.
DEMO_MODULES = [
    {
        "title": "Getting Started with AI Video",
        "description": "Understand the workflow and plan a short video project.",
        "topic_list": ["How AI video generation works", "Choosing a video format and audience", "Planning a simple 30-second concept"],
    },
    {
        "title": "Prompt Writing and Storyboarding",
        "description": "Turn an idea into a structured visual plan.",
        "topic_list": ["Writing clear scene prompts", "Creating a shot-by-shot storyboard", "Maintaining visual consistency"],
    },
    {
        "title": "Generating AI Video Clips",
        "description": "Explore text-to-video and image-to-video workflows.",
        "topic_list": ["Text-to-video fundamentals", "Image-to-video fundamentals", "Reviewing and refining generated clips"],
    },
    {
        "title": "Voiceovers, Music and Sound",
        "description": "Build a clear and engaging audio layer.",
        "topic_list": ["Preparing narration scripts", "Working with synthetic voice tools", "Selecting background music and sound effects"],
    },
    {
        "title": "Editing and Final Delivery",
        "description": "Assemble clips into a polished short-form video.",
        "topic_list": ["Arranging clips on a timeline", "Adding captions and transitions", "Exporting for social platforms"],
    },
    {
        "title": "Portfolio Project and Publishing",
        "description": "Bring the workflow together in a sample project.",
        "topic_list": ["Creating a promotional video concept", "Preparing platform-ready versions", "Presenting the finished project in a portfolio"],
    },
]

DEMO_PLANS = [
    {
        "name": "Starter Demo",
        "price": "₹499",
        "description": "Illustrative beginner plan",
        "feature_list": ["Core AI video workflow", "Prompt-writing exercises", "One guided sample project"],
        "is_popular": False,
    },
    {
        "name": "Creator Demo",
        "price": "₹999",
        "description": "Illustrative creator plan",
        "feature_list": ["Everything in Starter", "Voiceover and editing workflow", "Short-form video portfolio project"],
        "is_popular": True,
    },
    {
        "name": "Portfolio Demo",
        "price": "₹1,499",
        "description": "Illustrative project-focused plan",
        "feature_list": ["Everything in Creator", "Content planning templates", "Final project presentation checklist"],
        "is_popular": False,
    },
]

DEMO_FAQS = [
    {
        "question": "Do I need prior video-editing experience?",
        "answer": "No prior editing experience is assumed in this sample learning path. It starts with the basic workflow and introduces each stage step by step.",
    },
    {
        "question": "What will I learn to create?",
        "answer": "The example curriculum focuses on short-form videos, promotional concepts, voiceovers, captions and social-media-ready exports.",
    },
    {
        "question": "Do I need a powerful computer?",
        "answer": "Requirements depend on the AI tools you choose. Many generation tools run in a web browser, while editing performance depends on your device and the editor.",
    },
    {
        "question": "Are the plans and prices available for purchase?",
        "answer": "No. This is a portfolio demonstration. The plan names, prices and features are illustrative sample content; enrolment and payment are not available.",
    },
    {
        "question": "Is this an active training programme?",
        "answer": "This website is a software project demonstrating a course landing page and enquiry workflow. It does not represent an operating training provider or scheduled classes.",
    },
    {
        "question": "Will I receive a certificate or job placement?",
        "answer": "No certificate, job placement or earning outcome is being offered or promised by this demo website.",
    },
]


def home_context(form):
    """Everything the home page needs. It is also used when the form has an error."""
    modules = Module.objects.filter(is_active=True)
    plans = Plan.objects.filter(is_active=True)
    faqs = FAQ.objects.filter(is_active=True)

    return {
        "plans": plans if plans.exists() else DEMO_PLANS,
        "modules": modules if modules.exists() else DEMO_MODULES,
        "faqs": faqs if faqs.exists() else DEMO_FAQS,
        "testimonials": Testimonial.objects.filter(is_active=True),
        "videos": SampleVideo.objects.filter(is_active=True),
        "form": form,
        "using_demo_content": not (modules.exists() and plans.exists() and faqs.exists()),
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
