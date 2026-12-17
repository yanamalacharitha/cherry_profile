from django.db import migrations, models
import django.db.models.deletion
import django.core.validators

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name="Profile", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("full_name", models.CharField(default="Charitha Varshini", max_length=120)),
            ("headline", models.CharField(default="B.Tech Student | AI & ML Enthusiast", max_length=220)),
            ("short_intro", models.TextField(blank=True, default="I enjoy building useful digital experiences and learning how technology can solve real-world problems.")),
            ("about", models.TextField(blank=True)),
            ("profile_picture", models.ImageField(blank=True, null=True, upload_to="profile/")),
            ("location", models.CharField(blank=True, default="Proddatur, Andhra Pradesh, India", max_length=160)),
            ("email", models.EmailField(blank=True, default="yanamalacharitha1@gmail.com", max_length=254)),
            ("phone", models.CharField(blank=True, max_length=40)),
            ("college", models.CharField(blank=True, default="Chaitanya Bharathi Institute of Technology", max_length=180)),
            ("degree", models.CharField(blank=True, default="B.Tech – Computer Science and Engineering (AI & ML)", max_length=180)),
            ("graduation_year", models.PositiveIntegerField(default=2028)),
            ("cgpa", models.CharField(blank=True, default="8.0/10", max_length=20)),
            ("resume", models.FileField(blank=True, null=True, upload_to="documents/")),
            ("updated_at", models.DateTimeField(auto_now=True)),
        ]),
        migrations.CreateModel(name="Skill", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("name", models.CharField(max_length=80)),
            ("category", models.CharField(choices=[("Frontend","Frontend"),("Backend","Backend"),("Programming","Programming"),("Database","Database"),("Tools","Tools"),("Other","Other")], default="Other", max_length=30)),
            ("display_order", models.PositiveIntegerField(default=0)),
        ]),
        migrations.CreateModel(name="Education", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("qualification", models.CharField(max_length=180)),
            ("institution", models.CharField(max_length=180)),
            ("details", models.CharField(blank=True, max_length=240)),
            ("start_year", models.CharField(blank=True, max_length=20)),
            ("end_year", models.CharField(blank=True, max_length=20)),
            ("display_order", models.PositiveIntegerField(default=0)),
        ]),
        migrations.CreateModel(name="Project", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=140)),
            ("tagline", models.CharField(blank=True, max_length=220)),
            ("description", models.TextField()),
            ("image", models.ImageField(blank=True, null=True, upload_to="projects/")),
            ("technologies", models.CharField(blank=True, help_text="Separate technologies with commas.", max_length=300)),
            ("project_url", models.URLField(blank=True)),
            ("github_url", models.URLField(blank=True)),
            ("is_featured", models.BooleanField(default=False)),
            ("is_published", models.BooleanField(default=True)),
            ("display_order", models.PositiveIntegerField(default=0)),
        ]),
        migrations.CreateModel(name="Experience", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("role", models.CharField(max_length=160)),
            ("organization", models.CharField(max_length=160)),
            ("period", models.CharField(blank=True, max_length=100)),
            ("description", models.TextField(blank=True)),
            ("display_order", models.PositiveIntegerField(default=0)),
        ]),
        migrations.CreateModel(name="Certification", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("name", models.CharField(max_length=180)),
            ("issuer", models.CharField(blank=True, max_length=160)),
            ("year", models.CharField(blank=True, max_length=20)),
            ("certificate_image", models.ImageField(blank=True, null=True, upload_to="certifications/")),
            ("credential_url", models.URLField(blank=True)),
            ("display_order", models.PositiveIntegerField(default=0)),
        ]),
        migrations.CreateModel(name="SocialLink", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("platform", models.CharField(max_length=60)),
            ("url", models.URLField()),
            ("display_order", models.PositiveIntegerField(default=0)),
        ]),
        migrations.CreateModel(name="ContactMessage", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("name", models.CharField(max_length=100)),
            ("email", models.EmailField(max_length=254)),
            ("subject", models.CharField(blank=True, max_length=160)),
            ("message", models.TextField()),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("is_read", models.BooleanField(default=False)),
        ]),
    ]
