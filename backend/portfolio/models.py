import re

from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify


def validate_accent(value):
    """Accept a #rrggbb colour dark enough to read as link text on white."""
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise ValidationError("Enter a colour as # and six characters, for example #003893.")
    channels = [int(value[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    luminance = 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]
    if 1.05 / (luminance + 0.05) < 4.5:
        raise ValidationError("This colour is too light to read on white. Choose a darker one.")


class SingletonModel(models.Model):
    """A model with a single record, always stored under the same key."""

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        # An unsaved instance supplies the defaults if no record exists yet.
        return cls.objects.first() or cls()


class SiteSettings(SingletonModel):
    THEMES = [("light", "White background"), ("dark", "Black background")]

    accent_color = models.CharField(
        max_length=7,
        default="#003893",
        validators=[validate_accent],
        help_text="The one colour used next to black and white, for example #003893.",
    )
    default_theme = models.CharField(
        max_length=5,
        choices=THEMES,
        default="light",
        help_text="What a first-time visitor sees. Visitors can switch it themselves.",
    )
    meta_description = models.CharField(
        "search description",
        max_length=200,
        blank=True,
        help_text="The short text search engines and shared links show.",
    )
    projects_button = models.CharField(
        max_length=40, blank=True, default="See my work", help_text="Leave blank to hide the button."
    )
    contact_button = models.CharField(
        max_length=40, blank=True, default="Contact me", help_text="Leave blank to hide the button."
    )
    resume_button = models.CharField(
        max_length=40, default="Download resume (PDF)", help_text="Shown only when a resume is uploaded."
    )
    form_heading = models.CharField(max_length=80, default="Send a message")
    form_button = models.CharField(max_length=40, default="Send message")
    form_success = models.CharField(
        "message after sending", max_length=200, default="Thank you. Your message was sent."
    )
    footer_text = models.CharField(
        max_length=200, blank=True, help_text="Optional line beside the copyright notice."
    )

    class Meta:
        verbose_name = "site settings"
        verbose_name_plural = "site settings"

    def __str__(self):
        return "Site settings"


class Section(models.Model):
    ABOUT, PROJECTS, EXPERIENCE = "about", "projects", "experience"
    EDUCATION, SKILLS, CERTIFICATES = "education", "skills", "certificates"
    RESUME, BLOG, CONTACT = "resume", "blog", "contact"
    KEYS = [
        (key, key.capitalize())
        for key in (
            ABOUT, PROJECTS, EXPERIENCE, EDUCATION, SKILLS, CERTIFICATES, RESUME, BLOG, CONTACT,
        )
    ]

    key = models.CharField("section", max_length=20, choices=KEYS, unique=True, editable=False)
    menu_label = models.CharField(
        max_length=40, blank=True, help_text="Name in the menu. Leave blank to keep it out of the menu."
    )
    heading = models.CharField(max_length=160)
    intro = models.TextField(blank=True, help_text="Optional text under the heading.")
    sort_order = models.PositiveSmallIntegerField("order", default=0)
    is_visible = models.BooleanField("show", default=True)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name = "page section"

    def __str__(self):
        return self.get_key_display()

    @property
    def template(self):
        return f"portfolio/sections/{self.key}.html"


class Profile(SingletonModel):
    full_name = models.CharField(max_length=120, default="Durga Bahadur Kshetri")
    title = models.CharField(max_length=180, default="AI Enthusiast")
    interests_intro = models.CharField(
        "words before the changing subjects", max_length=80, blank=True, default="Curious about"
    )
    interests = models.TextField(
        "changing subjects",
        blank=True,
        default="Artificial Intelligence\nMachine Learning\nData Science",
        help_text="One per line. They are shown one after another. Leave blank to hide the line.",
    )
    tagline = models.CharField(
        "line under the title",
        max_length=240,
        blank=True,
        default="B.Sc. CSIT student at Ambition Guru College, Kathmandu",
    )
    photo = models.ImageField(
        upload_to="profile/",
        blank=True,
        help_text="A portrait photo, taller than it is wide. Leave empty to keep the current one.",
    )
    photo_black_and_white = models.BooleanField(
        default=False, help_text="Show the photo in black and white. The file itself is not changed."
    )
    summary = models.TextField(
        "about text",
        default=(
            "I am a B.Sc. CSIT student with a strong interest in Artificial "
            "Intelligence, Data Science and Machine Learning. I am currently "
            "developing practical skills in Python, TensorFlow and Keras through "
            "academic and personal projects."
        ),
    )
    availability = models.CharField(
        max_length=180, blank=True, default="", help_text="Optional line. Leave blank to hide it."
    )
    location = models.CharField(max_length=160, blank=True, default="Kathmandu, Kalanki, Nepal")
    email = models.EmailField(default="kshetiradurga27@gmail.com")
    phone = models.CharField(
        max_length=40, blank=True, default="+977 9746413181", help_text="Leave blank to hide it."
    )
    portfolio_url = models.URLField(default="https://durgakshetri.com.np/")

    class Meta:
        verbose_name = "profile"
        verbose_name_plural = "profile"

    def __str__(self):
        return self.full_name

    @property
    def interest_list(self):
        return [line.strip() for line in self.interests.splitlines() if line.strip()]

    @property
    def interests_sentence(self):
        *first, last = self.interest_list
        subjects = f"{', '.join(first)} and {last}" if first else last
        return f"{self.interests_intro} {subjects}.".strip()


class SocialLink(models.Model):
    label = models.CharField(max_length=40)
    url = models.URLField("address")
    sort_order = models.PositiveSmallIntegerField("order", default=0)
    is_visible = models.BooleanField("show", default=True)

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self):
        return self.label


class SkillGroup(models.Model):
    name = models.CharField(max_length=80)
    skills = models.TextField(help_text="One skill per line.")
    sort_order = models.PositiveSmallIntegerField("order", default=0)
    is_visible = models.BooleanField("show", default=True)

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self):
        return self.name

    @property
    def skill_list(self):
        return [line.strip() for line in self.skills.splitlines() if line.strip()]


class Project(models.Model):
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    technologies = models.CharField(max_length=300, blank=True, help_text="Separate with commas.")
    details = models.TextField(
        blank=True, help_text="Facts about the project, one per line, written as Label: value."
    )
    image = models.ImageField(upload_to="projects/", blank=True)
    image_description = models.CharField(
        max_length=300, blank=True, help_text="Describes the image for people who cannot see it."
    )
    repository_url = models.URLField(blank=True)
    sort_order = models.PositiveSmallIntegerField("order", default=0)
    featured = models.BooleanField(default=False, help_text="Featured projects come first.")
    published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-featured", "sort_order", "-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    @property
    def detail_list(self):
        pairs = (line.partition(":") for line in self.details.splitlines() if line.strip())
        return [(label.strip(), value.strip()) for label, _, value in pairs]


class Experience(models.Model):
    position = models.CharField(max_length=180)
    organization = models.CharField(max_length=180)
    duration = models.CharField(max_length=80)
    location = models.CharField(max_length=120, blank=True)
    responsibilities = models.TextField(help_text="One responsibility per line.")
    sort_order = models.PositiveSmallIntegerField("order", default=0)
    is_visible = models.BooleanField("show", default=True)

    class Meta:
        ordering = ["sort_order", "id"]
        verbose_name_plural = "experience"

    def __str__(self):
        return f"{self.position}, {self.organization}"

    @property
    def responsibility_list(self):
        return [line.strip() for line in self.responsibilities.splitlines() if line.strip()]


class Education(models.Model):
    qualification = models.CharField(max_length=180)
    institution = models.CharField(max_length=180)
    duration = models.CharField(max_length=80)
    details = models.TextField(blank=True)
    sort_order = models.PositiveSmallIntegerField("order", default=0)
    is_visible = models.BooleanField("show", default=True)

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self):
        return f"{self.qualification}, {self.institution}"


class Certificate(models.Model):
    title = models.CharField(max_length=180)
    institution = models.CharField(max_length=180, blank=True)
    issued_on = models.DateField(null=True, blank=True)
    credential_url = models.URLField(blank=True)
    image = models.ImageField(upload_to="certificates/", blank=True)
    is_visible = models.BooleanField("show", default=True)

    class Meta:
        ordering = ["-issued_on", "title"]

    def __str__(self):
        return self.title


class Resume(SingletonModel):
    title = models.CharField(max_length=120, default="Resume")
    pdf = models.FileField(
        upload_to="documents/",
        validators=[FileExtensionValidator(allowed_extensions=["pdf"])],
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "resume"

    def __str__(self):
        return self.title


class BlogCategory(models.Model):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        verbose_name_plural = "blog categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    category = models.ForeignKey(
        BlogCategory, on_delete=models.SET_NULL, null=True, blank=True
    )
    excerpt = models.TextField(blank=True)
    content = models.TextField()
    cover_image = models.ImageField(upload_to="blog/", blank=True)
    published_at = models.DateTimeField(default=timezone.now)
    is_published = models.BooleanField(default=False)

    class Meta:
        ordering = ["-published_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog_detail", kwargs={"slug": self.slug})

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField("read", default=False)

    class Meta:
        ordering = ["-submitted_at"]

    def __str__(self):
        return f"{self.name}: {self.subject}"
