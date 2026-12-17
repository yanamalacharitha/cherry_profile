from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Profile(models.Model):
    full_name = models.CharField(max_length=120, default="Charitha Varshini")
    headline = models.CharField(max_length=220, default="B.Tech Student | AI & ML Enthusiast")
    short_intro = models.TextField(blank=True, default="I enjoy building useful digital experiences and learning how technology can solve real-world problems.")
    about = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to="profile/", blank=True, null=True)
    location = models.CharField(max_length=160, blank=True, default="Proddatur, Andhra Pradesh, India")
    email = models.EmailField(blank=True, default="yanamalacharitha1@gmail.com")
    phone = models.CharField(max_length=40, blank=True)
    college = models.CharField(max_length=180, blank=True, default="Chaitanya Bharathi Institute of Technology")
    degree = models.CharField(max_length=180, blank=True, default="B.Tech – Computer Science and Engineering (AI & ML)")
    graduation_year = models.PositiveIntegerField(default=2028)
    cgpa = models.CharField(max_length=20, blank=True, default="8.0/10")
    resume = models.FileField(upload_to="documents/", blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.full_name

class Skill(models.Model):
    CATEGORY_CHOICES = [
        ("Frontend", "Frontend"), ("Backend", "Backend"),
        ("Programming", "Programming"), ("Database", "Database"),
        ("Tools", "Tools"), ("Other", "Other"),
    ]
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="Other")
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return f"{self.name} ({self.category})"

class Education(models.Model):
    qualification = models.CharField(max_length=180)
    institution = models.CharField(max_length=180)
    details = models.CharField(max_length=240, blank=True)
    start_year = models.CharField(max_length=20, blank=True)
    end_year = models.CharField(max_length=20, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-end_year"]

    def __str__(self):
        return f"{self.qualification} – {self.institution}"

class Project(models.Model):
    title = models.CharField(max_length=140)
    tagline = models.CharField(max_length=220, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    technologies = models.CharField(max_length=300, blank=True, help_text="Separate technologies with commas.")
    project_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-is_featured", "title"]

    def __str__(self):
        return self.title

class Experience(models.Model):
    role = models.CharField(max_length=160)
    organization = models.CharField(max_length=160)
    period = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return f"{self.role} – {self.organization}"

class Certification(models.Model):
    name = models.CharField(max_length=180)
    issuer = models.CharField(max_length=160, blank=True)
    year = models.CharField(max_length=20, blank=True)
    certificate_image = models.ImageField(upload_to="certifications/", blank=True, null=True)
    credential_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-year"]

    def __str__(self):
        return self.name

class SocialLink(models.Model):
    platform = models.CharField(max_length=60)
    url = models.URLField()
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "platform"]

    def __str__(self):
        return self.platform

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=160, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} – {self.created_at:%d %b %Y}"
