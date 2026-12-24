from django.db import migrations

OLD = "Rajarshi Janak University\nFourth semester\nSemester GPAs: 3.10, 3.45"
NEW = (
    "Rajarshi Janak University\nCurrently studying in the 5th Semester\n\n"
    "Semester wise GPA:\n• 1st Semester: 3.10\n• 2nd Semester: 3.45\n• 3rd Semester: 3.60"
)


def update_details(apps, schema_editor):
    apps.get_model("portfolio", "Education").objects.filter(details=OLD).update(details=NEW)


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0008_changing_subjects")]
    operations = [migrations.RunPython(update_details, migrations.RunPython.noop)]
