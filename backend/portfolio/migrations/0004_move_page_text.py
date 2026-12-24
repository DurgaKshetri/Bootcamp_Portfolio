"""Moves the text that used to be written in the templates into the database."""

from django.db import migrations

SECTIONS = [
    ("about", "About", "Building a foundation in intelligent systems"),
    ("projects", "Projects", "Projects"),
    ("experience", "Experience", "Learning through real work"),
    ("education", "Education", "Education"),
    ("skills", "Skills", "Skills and tools"),
    ("certificates", "Certificates", "Certificates"),
    ("resume", "Resume", "Resume"),
    ("blog", "Blog", "Blog"),
    ("contact", "Contact", "Contact"),
]

SKILLS = [
    ("Programming", ["Python", "C (basic)", "C++ (basic)"]),
    (
        "AI and data science",
        [
            "Artificial Intelligence",
            "Machine Learning (currently learning)",
            "Deep Learning (currently learning)",
            "TensorFlow",
            "Keras",
        ],
    ),
    ("Development", ["Google Colab", "VS Code", "Git (basic)", "GitHub (basic)"]),
    ("AI tools", ["ChatGPT", "Claude", "Grok AI", "Google AI Tools", "Basic prompt engineering"]),
    (
        "Content and SEO",
        [
            "AI-assisted content",
            "SEO",
            "Digital content optimization",
            "Short-form video editing",
        ],
    ),
    (
        "Ways of working",
        ["Problem solving", "Communication", "Time management", "Social media management"],
    ),
]

# (model, field, original text, new text). Text already edited in the admin is kept.
CHANGES = [
    (
        "Profile",
        "title",
        "AI & Data Science Enthusiast | B.Sc. CSIT Student | Aspiring AI Engineer",
        "AI Enthusiast",
    ),
    ("Profile", "availability", "Open to learning opportunities and internships", ""),
    (
        "Profile",
        "summary",
        "B.Sc. CSIT student with a strong interest in Artificial Intelligence, "
        "Data Science, and Machine Learning. Currently developing practical "
        "skills in Python, TensorFlow, and Keras through academic and personal "
        "projects.",
        "I am a B.Sc. CSIT student with a strong interest in Artificial "
        "Intelligence, Data Science and Machine Learning. I am currently "
        "developing practical skills in Python, TensorFlow and Keras through "
        "academic and personal projects.",
    ),
    ("Experience", "duration", "1 Year", "1 year"),
    ("Experience", "duration", "4 Months", "4 months"),
    ("Experience", "location", "Kathmandu", ""),
    (
        "Education",
        "details",
        "Rajarshi Janak University · Fourth Semester · Semester GPAs: 3.10, 3.45",
        "Rajarshi Janak University\nFourth semester\nSemester GPAs: 3.10, 3.45",
    ),
    (
        "Project",
        "description",
        "Built a convolutional neural network to classify cat and dog images "
        "using the Microsoft Cats & Dogs dataset. Applied image preprocessing "
        "and visualized training and validation accuracy.",
        "I built a convolutional neural network that decides whether a photo "
        "shows a cat or a dog. I removed corrupted images from the dataset, "
        "rotated, zoomed and flipped the training photos, and plotted training "
        "against validation accuracy.",
    ),
]

# Taken from the notebook in the project's own repository.
CNN_REPOSITORY = "https://github.com/DurgaKshetri/CNNproject"
CNN_DETAILS = "\n".join(
    [
        "Dataset: Microsoft Cats and Dogs",
        "Input: 128 × 128 pixel photos",
        "Split: 80% training, 20% validation",
        "Training: 10 epochs, Adam optimizer",
    ]
)


def move_text(apps, schema_editor):
    def model(name):
        return apps.get_model("portfolio", name)

    for order, (key, label, heading) in enumerate(SECTIONS, start=1):
        model("Section").objects.get_or_create(
            key=key,
            defaults={"menu_label": label, "heading": heading, "sort_order": order * 10},
        )
    for order, (name, skills) in enumerate(SKILLS, start=1):
        model("SkillGroup").objects.get_or_create(
            name=name, defaults={"skills": "\n".join(skills), "sort_order": order * 10}
        )
    for name, field, old, new in CHANGES:
        model(name).objects.filter(**{field: old}).update(**{field: new})
    model("Project").objects.filter(
        slug="cats-vs-dogs-image-classification-using-cnn", details="", repository_url=""
    ).update(details=CNN_DETAILS, repository_url=CNN_REPOSITORY)
    model("SiteSettings").objects.get_or_create(
        pk=1,
        defaults={
            "meta_description": "Durga Bahadur Kshetri is a B.Sc. CSIT student in "
            "Kathmandu, Nepal, interested in AI, machine learning and data science."
        },
    )
    profile = model("Profile").objects.first()
    if profile:
        for order, (label, url) in enumerate(
            [("GitHub", profile.github_url), ("LinkedIn", profile.linkedin_url)], start=1
        ):
            if url:
                model("SocialLink").objects.get_or_create(
                    label=label, defaults={"url": url, "sort_order": order * 10}
                )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0003_editable_site")]
    operations = [migrations.RunPython(move_text, migrations.RunPython.noop)]
