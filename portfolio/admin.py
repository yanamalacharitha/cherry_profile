from django.contrib import admin
from .models import Profile, Skill, Education, Project, Experience, Certification, SocialLink, ContactMessage

admin.site.site_header = "Charitha Portfolio Administration"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage every section of your portfolio"

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Personal details", {"fields": ("full_name", "headline", "short_intro", "about", "profile_picture", "location", "email", "phone")}),
        ("Education summary", {"fields": ("college", "degree", "graduation_year", "cgpa")}),
        ("Downloads", {"fields": ("resume",)}),
    )
    def has_add_permission(self, request):
        return not Profile.objects.exists()

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "display_order")
    list_filter = ("category",)
    search_fields = ("name",)
    ordering = ("display_order", "name")

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "start_year", "end_year", "display_order")
    search_fields = ("qualification", "institution")

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "is_featured", "is_published", "display_order")
    list_filter = ("is_featured", "is_published")
    search_fields = ("title", "description", "technologies")
    list_editable = ("is_featured", "is_published", "display_order")

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "organization", "period", "display_order")
    search_fields = ("role", "organization")

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("name", "issuer", "year", "display_order")
    search_fields = ("name", "issuer")

@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ("platform", "url", "display_order")

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
    list_editable = ("is_read",)
