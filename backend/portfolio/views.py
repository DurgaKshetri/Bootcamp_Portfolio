from django.contrib import messages
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import ContactForm
from .models import (
    BlogPost,
    Certificate,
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


def visible_sections():
    """Sections switched on in the admin, leaving out any with nothing to show."""
    content = {
        Section.PROJECTS: Project.objects.filter(published=True),
        Section.EXPERIENCE: Experience.objects.filter(is_visible=True),
        Section.EDUCATION: Education.objects.filter(is_visible=True),
        Section.SKILLS: SkillGroup.objects.filter(is_visible=True),
        Section.CERTIFICATES: Certificate.objects.filter(is_visible=True),
        Section.RESUME: Resume.objects.exclude(pdf=""),
        Section.BLOG: BlogPost.objects.filter(is_published=True),
    }
    return [
        section
        for section in Section.objects.filter(is_visible=True)
        if section.key not in content or content[section.key].exists()
    ]


def site_context(request):
    return {
        "site": SiteSettings.load(),
        "profile": Profile.load(),
        "social_links": SocialLink.objects.filter(is_visible=True),
        "sections": visible_sections(),
        "has_resume": Resume.objects.exclude(pdf="").exists(),
    }


@require_http_methods(["GET", "POST"])
def home(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, SiteSettings.load().form_success)
            return redirect(f"{request.path}#contact")
        messages.error(request, "Your message was not sent. Please correct the fields below.")
    else:
        form = ContactForm()

    context = {
        "form": form,
        "projects": Project.objects.filter(published=True),
        "experiences": Experience.objects.filter(is_visible=True),
        "education_items": Education.objects.filter(is_visible=True),
        "skill_groups": SkillGroup.objects.filter(is_visible=True),
        "certificates": Certificate.objects.filter(is_visible=True),
        "posts": BlogPost.objects.filter(is_published=True)[:3],
    }
    return render(request, "portfolio/home.html", context)


def blog_list(request):
    return render(
        request,
        "portfolio/blog.html",
        {"posts": BlogPost.objects.filter(is_published=True)},
    )


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    return render(request, "portfolio/blog_detail.html", {"post": post})


def resume_download(request):
    resume = Resume.objects.first()
    if not resume or not resume.pdf:
        raise Http404("A resume PDF has not been uploaded yet.")
    return redirect(resume.pdf.url)
