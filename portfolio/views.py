from django.conf import settings
from django.core.mail import send_mail
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from .forms import ContactForm
from .models import (
    HeroKeyword, TypedRole, Statistic, AboutCard, SkillCategory,
    Experience, Project, Achievement, Certification, Education, Testimonial,
)


# Fixed float positions around the hero (cycled if more keywords exist).
_POSITIONS = [
    "left:6%;top:14%;--dur:7s;--delay:0s",
    "left:11%;top:26%;--dur:8s;--delay:.6s",
    "left:4%;top:42%;--dur:6.5s;--delay:1.1s",
    "left:10%;top:60%;--dur:7.5s;--delay:.3s",
    "right:7%;top:14%;--dur:7.2s;--delay:.5s",
    "right:5%;top:30%;--dur:8.4s;--delay:1.3s",
    "right:10%;top:48%;--dur:6.8s;--delay:.9s",
    "right:6%;top:64%;--dur:7.6s;--delay:.2s",
]


def index(request):
    keywords = list(HeroKeyword.objects.all())
    keyword_items = [(kw, _POSITIONS[i % len(_POSITIONS)]) for i, kw in enumerate(keywords)]
    context = {
        "keyword_items": keyword_items,
        "roles": TypedRole.objects.all(),
        "stats": Statistic.objects.all(),
        "about_cards": AboutCard.objects.all(),
        "skill_categories": SkillCategory.objects.prefetch_related("skills"),
        "experiences": Experience.objects.prefetch_related("highlights"),
        "projects": Project.objects.filter(is_featured=True).prefetch_related("features"),
        "achievements": Achievement.objects.all(),
        "certifications": Certification.objects.all(),
        "education": Education.objects.all(),
        "testimonials": Testimonial.objects.all(),
        "contact_form": ContactForm(),
    }
    return render(request, "portfolio/index.html", context)


@require_POST
def contact_submit(request):
    """AJAX endpoint for the contact form. Returns JSON."""
    form = ContactForm(request.POST)
    if form.is_valid():
        msg = form.save()
        try:
            send_mail(
                subject=f"[Portfolio] New message from {msg.name}",
                message=f"From: {msg.name} <{msg.email}>\n\n{msg.message}",
                from_email=None,
                recipient_list=[settings.CONTACT_NOTIFY_TO],
                fail_silently=True,
            )
        except Exception:
            pass
        return JsonResponse({"ok": True, "message": "Message sent! I'll get back to you soon."})
    return JsonResponse({"ok": False, "errors": form.errors}, status=400)
