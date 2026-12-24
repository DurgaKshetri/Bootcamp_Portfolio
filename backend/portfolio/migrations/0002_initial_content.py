from django.db import migrations


def add_initial_content(apps, schema_editor):
    Profile = apps.get_model("portfolio", "Profile")
    Project = apps.get_model("portfolio", "Project")
    Experience = apps.get_model("portfolio", "Experience")
    Education = apps.get_model("portfolio", "Education")
    Profile.objects.get_or_create(full_name="Durga Bahadur Kshetri")
    Project.objects.get_or_create(
        slug="cats-vs-dogs-image-classification-using-cnn",
        defaults={
            "title": "Cats vs Dogs Image Classification using CNN",
            "description": (
                "Built a convolutional neural network to classify cat and dog images "
                "using the Microsoft Cats & Dogs dataset. Applied image preprocessing "
                "and visualized training and validation accuracy."
            ),
            "technologies": "Python, TensorFlow, Keras",
            "featured": True,
            "published": True,
        },
    )
    Experience.objects.get_or_create(
        position="Digital Marketing Trainee & Video Content Support",
        organization="Ambition Guru Company",
        defaults={
            "duration": "1 Year",
            "sort_order": 1,
            "responsibilities": (
                "Managed social media presence across Facebook, Instagram, and TikTok.\n"
                "Wrote SEO-optimized blog content.\n"
                "Supported promotional and educational campaigns.\n"
                "Edited short-form videos for online platforms."
            ),
        },
    )
    Experience.objects.get_or_create(
        position="Program & Technical Support Assistant",
        organization="Unnati Nepal Foundation",
        defaults={
            "duration": "4 Months",
            "location": "Kathmandu",
            "sort_order": 2,
            "responsibilities": (
                "Prepared reports on educational programs and field activities.\n"
                "Coordinated exam-related communication with students, teachers, and principals.\n"
                "Provided technical support for data collection and reporting.\n"
                "Supported digital documentation workflows."
            ),
        },
    )
    Education.objects.get_or_create(
        qualification="B.Sc. Computer Science and Information Technology",
        institution="Ambition Guru College, Putalisadak, Kathmandu",
        defaults={
            "duration": "October 2024 – October 2028",
            "sort_order": 1,
            "details": "Rajarshi Janak University · Fourth Semester · Semester GPAs: 3.10, 3.45",
        },
    )
    Education.objects.get_or_create(
        qualification="+2 Science",
        institution="Sukraraj Higher Secondary School, Pokhara",
        defaults={"duration": "2021 – 2023", "sort_order": 2, "details": "GPA: 3.00"},
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0001_initial")]
    operations = [migrations.RunPython(add_initial_content, migrations.RunPython.noop)]
