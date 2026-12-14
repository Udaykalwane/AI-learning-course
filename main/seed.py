import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from main.models import FAQ, Module, Plan  # noqa: E402

# ---------- Plans ----------
if Plan.objects.exists():
    print("Plans already exist, skipped.")
else:
    Plan.objects.create(
        name="Basic", price="999", order=1,
        description="Learn at your own pace",
        features="Recorded video lessons\nAll course modules\nPrompt library",
    )
    Plan.objects.create(
        name="Pro", price="2,999", order=2, is_popular=True,
        description="Learn with live support",
        features="Everything in Basic\nLive Q&A sessions\nPrivate community group",
    )
    Plan.objects.create(
        name="Premium", price="5,999", order=3,
        description="Learn with a mentor",
        features="Everything in Pro\nPersonal mentorship\nFeedback on your projects",
    )
    print("Plans added.")

# ---------- Curriculum ----------
modules = [
    ("Introduction to AI Video", "What is possible and how the full workflow works",
     ["What AI video can and cannot do", "From idea to final video", "Setting up your tools"]),
    ("Scriptwriting and Storyboarding", "Turn ideas into scripts with AI chatbots",
     ["Writing a script with AI", "Breaking it into scenes", "Planning shots"]),
    ("Text-to-Video Tools", "Create video clips from written prompts",
     ["The most popular AI video tools", "Your first AI video", "Fixing bad results"]),
    ("Image-to-Video and AI Images", "Bring images to life and keep characters consistent",
     ["Making AI images", "Turning images into video", "Consistent characters and scenes"]),
    ("Prompt Engineering for Video", "Write prompts that give better videos",
     ["Camera moves", "Lighting and style", "Prompt templates"]),
    ("AI Voiceover and Lip-Sync", "Add natural voices to your videos",
     ["Creating AI voices", "Syncing voice with video", "Voice cloning basics"]),
    ("AI Avatars", "Make talking-head videos without a camera",
     ["Choosing an avatar", "Writing for avatars", "Making explainer videos"]),
    ("Editing and Finishing", "Polish your videos like a pro",
     ["Cutting and joining clips", "Subtitles and music", "Exporting for each platform"]),
    ("Reels, Shorts and Ads", "Make videos for social media and business",
     ["Short video formats", "Product videos and ads", "Hooks that keep viewers watching"]),
    ("Earning with AI Video", "Turn your skill into income",
     ["Freelancing and finding clients", "Pricing your work", "Growing your own channel"]),
    ("Final Project", "Make a complete video from start to finish",
     ["Plan your project", "Create and edit it", "Review and certificate"]),
]

if Module.objects.exists():
    print("Modules already exist, skipped.")
else:
    for number, (title, description, topics) in enumerate(modules, start=1):
        Module.objects.create(
            title=title, description=description,
            topics="\n".join(topics), order=number,
        )
    print("Modules added.")

# ---------- FAQ ----------
faqs = [
    ("Do I need any editing experience?",
     "No. The course starts from zero and explains everything step by step."),
    ("Do I need an expensive computer?",
     "Most AI video tools work in your web browser, so a normal laptop is enough."),
    ("Which AI tools will I learn?",
     "We cover the most popular AI tools for video, images, voice and editing. We update the list as tools change."),
    ("How do I join?",
     "Fill in the enquiry form on this page. We will contact you on WhatsApp with all the details."),
]

if FAQ.objects.exists():
    print("FAQs already exist, skipped.")
else:
    for number, (question, answer) in enumerate(faqs, start=1):
        FAQ.objects.create(question=question, answer=answer, order=number)
    print("FAQs added.")