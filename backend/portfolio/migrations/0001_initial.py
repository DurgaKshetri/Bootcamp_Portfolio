import django.core.validators
import django.db.models.deletion
import django.utils.timezone
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="BlogCategory",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=80, unique=True)),
                ("slug", models.SlugField(blank=True, unique=True)),
            ],
        ),
        migrations.CreateModel(
            name="ContactMessage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254)),
                ("subject", models.CharField(max_length=180)),
                ("message", models.TextField()),
                ("submitted_at", models.DateTimeField(auto_now_add=True)),
                ("is_read", models.BooleanField(default=False)),
            ],
            options={"ordering": ["-submitted_at"]},
        ),
        migrations.CreateModel(
            name="Education",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("qualification", models.CharField(max_length=180)),
                ("institution", models.CharField(max_length=180)),
                ("duration", models.CharField(max_length=80)),
                ("details", models.TextField(blank=True)),
                ("sort_order", models.PositiveSmallIntegerField(default=0)),
                ("is_visible", models.BooleanField(default=True)),
            ],
            options={"ordering": ["sort_order", "id"]},
        ),
        migrations.CreateModel(
            name="Experience",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("position", models.CharField(max_length=180)),
                ("organization", models.CharField(max_length=180)),
                ("duration", models.CharField(max_length=80)),
                ("location", models.CharField(blank=True, max_length=120)),
                ("responsibilities", models.TextField(help_text="One responsibility per line.")),
                ("sort_order", models.PositiveSmallIntegerField(default=0)),
                ("is_visible", models.BooleanField(default=True)),
            ],
            options={"ordering": ["sort_order", "id"], "verbose_name_plural": "experience"},
        ),
        migrations.CreateModel(
            name="Profile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(default="Durga Bahadur Kshetri", max_length=120)),
                ("title", models.CharField(default="AI & Data Science Enthusiast | B.Sc. CSIT Student | Aspiring AI Engineer", max_length=180)),
                ("location", models.CharField(default="Kathmandu, Kalanki, Nepal", max_length=160)),
                ("email", models.EmailField(default="kshetiradurga27@gmail.com", max_length=254)),
                ("phone", models.CharField(default="+977 9746413181", max_length=40)),
                ("github_url", models.URLField(default="https://github.com/DurgaKshetri")),
                ("linkedin_url", models.URLField(default="https://www.linkedin.com/in/durga-kshetri-aa2148348/")),
                ("portfolio_url", models.URLField(default="https://durgakshetri.com.np/")),
                ("summary", models.TextField(default="B.Sc. CSIT student with a strong interest in Artificial Intelligence, Data Science, and Machine Learning. Currently developing practical skills in Python, TensorFlow, and Keras through academic and personal projects.")),
                ("availability", models.CharField(default="Open to learning opportunities and internships", max_length=180)),
            ],
            options={"verbose_name": "profile", "verbose_name_plural": "profile"},
        ),
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=180)),
                ("slug", models.SlugField(blank=True, unique=True)),
                ("description", models.TextField()),
                ("technologies", models.CharField(blank=True, max_length=300)),
                ("repository_url", models.URLField(blank=True)),
                ("featured", models.BooleanField(default=False)),
                ("published", models.BooleanField(default=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-featured", "-created_at"]},
        ),
        migrations.CreateModel(
            name="Resume",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(default="Resume", max_length=120)),
                ("pdf", models.FileField(upload_to="documents/", validators=[django.core.validators.FileExtensionValidator(allowed_extensions=["pdf"])])),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name="Certificate",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=180)),
                ("institution", models.CharField(blank=True, max_length=180)),
                ("issued_on", models.DateField(blank=True, null=True)),
                ("credential_url", models.URLField(blank=True)),
                ("image", models.ImageField(blank=True, upload_to="certificates/")),
                ("is_visible", models.BooleanField(default=True)),
            ],
            options={"ordering": ["-issued_on", "title"]},
        ),
        migrations.CreateModel(
            name="BlogPost",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=200)),
                ("slug", models.SlugField(blank=True, unique=True)),
                ("excerpt", models.TextField(blank=True)),
                ("content", models.TextField()),
                ("cover_image", models.ImageField(blank=True, upload_to="blog/")),
                ("published_at", models.DateTimeField(default=django.utils.timezone.now)),
                ("is_published", models.BooleanField(default=False)),
                ("category", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to="portfolio.blogcategory")),
            ],
            options={"ordering": ["-published_at"]},
        ),
    ]
