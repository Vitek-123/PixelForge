from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import migrations, models
import django.db.models.deletion


def processing_fields():
    return [
        ("pixel_size", models.PositiveIntegerField(default=8, verbose_name="Размер пикселя", validators=[MinValueValidator(1), MaxValueValidator(32)])),
        ("colors", models.PositiveIntegerField(default=16, verbose_name="Количество цветов", validators=[MinValueValidator(2), MaxValueValidator(64)])),
        ("brightness", models.IntegerField(default=0, verbose_name="Яркость", validators=[MinValueValidator(-100), MaxValueValidator(100)])),
        ("contrast", models.IntegerField(default=0, verbose_name="Контрастность", validators=[MinValueValidator(-100), MaxValueValidator(100)])),
        ("saturation", models.IntegerField(default=0, verbose_name="Насыщенность", validators=[MinValueValidator(-100), MaxValueValidator(100)])),
    ]


def primary_key():
    return ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID"))


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="Preset",
            fields=[
                primary_key(),
                *processing_fields(),
                ("name", models.CharField(max_length=100, verbose_name="Название")),
            ],
            options={
                "db_table": "presets",
                "verbose_name": "Пресет",
                "verbose_name_plural": "Пресеты",
            },
        ),
        migrations.CreateModel(
            name="History",
            fields=[
                primary_key(),
                *processing_fields(),
                ("filename", models.CharField(max_length=255, verbose_name="Название файла")),
                ("original", models.ImageField(upload_to="originals/", verbose_name="Оригинал")),
                ("result", models.ImageField(upload_to="results/", verbose_name="Результат")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")),
                ("preset", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to="generator.preset", verbose_name="Пресет")),
                ("user", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="pixel_history", to=settings.AUTH_USER_MODEL, verbose_name="Пользователь")),
            ],
            options={
                "db_table": "history",
                "ordering": ["-created_at"],
                "verbose_name": "Преобразование",
                "verbose_name_plural": "История преобразований",
            },
        ),
        migrations.CreateModel(
            name="Export",
            fields=[
                primary_key(),
                ("format", models.CharField(default="PNG", max_length=10, verbose_name="Формат")),
                ("file_path", models.CharField(max_length=255, verbose_name="Путь к файлу")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Дата экспорта")),
                ("history", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="generator.history", verbose_name="Преобразование")),
            ],
            options={
                "db_table": "exports",
                "verbose_name": "Экспорт",
                "verbose_name_plural": "Экспорты",
            },
        ),
    ]
