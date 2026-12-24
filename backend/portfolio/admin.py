from django.contrib import admin
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.html import format_html

from .models import (
    BlogCategory,
    BlogPost,
    Certificate,
    ContactMessage,
    Education,
    Experience,
    Profile,
    Project,
    Resume,
    Section,
    SiteSettings,
    SkillGroup,
    SocialLink,
)

admin.site.site_header = "Portfolio admin"
admin.site.site_title = "Portfolio admin"
admin.site.index_title = "Edit your portfolio"


class SingletonAdmin(admin.ModelAdmin):
    """Opens the single record directly instead of a one-row list."""

    def has_add_permission(self, request):
        return super().has_add_permission(request) and not self.model.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        info = self.model._meta.app_label, self.model._meta.model_name
        record = self.model.objects.first()
        if record:
            return redirect(reverse("admin:%s_%s_change" % info, args=[record.pk]))
        return redirect(reverse("admin:%s_%s_add" % info))


@admin.register(SiteSettings)
class SiteSettingsAdmin(SingletonAdmin):
    fieldsets = [
        ("Appearance", {"fields": ["accent_color", "default_theme"]}),
        ("Buttons", {"fields": ["projects_button", "contact_button", "resume_button"]}),
        ("Contact form", {"fields": ["form_heading", "form_button", "form_success"]}),
        ("Footer and search engines", {"fields": ["footer_text", "meta_description"]}),
    ]


@admin.register(Profile)
class ProfileAdmin(SingletonAdmin):
    fieldsets = [
        ("Top of the page", {"fields": ["full_name", "title", "interests_intro", "interests", "tagline", "availability"]}),
        ("Photo", {"fields": ["photo", "photo_black_and_white"]}),
        ("About", {"fields": ["summary"]}),
        ("Contact details", {"fields": ["email", "phone", "location"]}),
    ]


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ("key", "heading", "menu_label", "sort_order", "is_visible")
    list_editable = ("heading", "menu_label", "sort_order", "is_visible")
    fields = ("heading", "intro", "menu_label", "sort_order", "is_visible")

    # The sections are fixed. They can be hidden and reordered, not added or removed.
    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ("label", "url", "sort_order", "is_visible")
    list_editable = ("sort_order", "is_visible")


@admin.register(SkillGroup)
class SkillGroupAdmin(admin.ModelAdmin):
    list_display = ("name", "sort_order", "is_visible")
    list_editable = ("sort_order", "is_visible")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "sort_order", "featured", "published")
    list_editable = ("sort_order", "featured", "published")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("position", "organization", "duration", "sort_order", "is_visible")
    list_editable = ("duration", "sort_order", "is_visible")


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "duration", "sort_order", "is_visible")
    list_editable = ("duration", "sort_order", "is_visible")


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("title", "institution", "issued_on", "is_visible")
    list_editable = ("is_visible",)


@admin.register(Resume)
class ResumeAdmin(SingletonAdmin):
    # Deleting the record is how the resume is taken off the site.
    def has_delete_permission(self, request, obj=None):
        return admin.ModelAdmin.has_delete_permission(self, request, obj)


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "published_at", "is_published")
    list_editable = ("is_published",)
    list_filter = ("is_published", "category")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "reply_to", "submitted_at", "is_read")
    list_filter = ("is_read", "submitted_at")
    readonly_fields = ("name", "reply_to", "subject", "message", "submitted_at")
    fields = ("name", "reply_to", "subject", "message", "submitted_at", "is_read")
    list_editable = ("is_read",)

    def has_add_permission(self, request):
        return False

    @admin.display(description="email", ordering="email")
    def reply_to(self, obj):
        return format_html('<a href="mailto:{0}">{0}</a>', obj.email)
