from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from .models import Profile, Skill, Education, Project, Experience, Certification, SocialLink, ContactMessage

def home(request):
    context = {
        "profile": Profile.objects.first(),
        "skills": Skill.objects.all(),
        "education_list": Education.objects.all(),
        "projects": Project.objects.filter(is_published=True),
        "experiences": Experience.objects.all(),
        "certifications": Certification.objects.all(),
        "social_links": SocialLink.objects.all(),
    }
    return render(request, "portfolio/home.html", context)

@require_POST
def contact(request):
    name = request.POST.get("name", "").strip()
    email = request.POST.get("email", "").strip()
    subject = request.POST.get("subject", "").strip()
    message = request.POST.get("message", "").strip()
    if not name or not email or not message:
        messages.error(request, "Please complete your name, email and message.")
    elif len(name) > 100 or len(subject) > 160 or len(message) > 5000:
        messages.error(request, "Please shorten one or more fields.")
    else:
        ContactMessage.objects.create(name=name, email=email, subject=subject, message=message)
        messages.success(request, "Thank you! Your message has been sent.")
    return redirect("home")
