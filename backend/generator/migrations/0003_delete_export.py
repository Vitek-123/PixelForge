from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("generator", "0002_preset_user"),
    ]

    operations = [
        migrations.DeleteModel(name="Export"),
    ]
