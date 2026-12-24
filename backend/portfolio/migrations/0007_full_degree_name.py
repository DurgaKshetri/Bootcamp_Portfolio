from django.db import migrations

FULL = "Bachelor of Science in Computer Science and Information Technology"
FIELDS = [("Profile", "tagline"), ("Profile", "summary"), ("SiteSettings", "meta_description"), ("Education", "qualification")]
SHORT = ["B.Sc. Computer Science and Information Technology", "B.Sc. CSIT"]


def write_in_full(apps, schema_editor):
    for model, field in FIELDS:
        for row in apps.get_model("portfolio", model).objects.all():
            text = getattr(row, field)
            for short in SHORT:
                text = text.replace(short, FULL)
            if text != getattr(row, field):
                setattr(row, field, text)
                row.save(update_fields=[field])


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0006_photo_in_colour")]
    operations = [migrations.RunPython(write_in_full, migrations.RunPython.noop)]
