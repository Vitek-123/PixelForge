from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


class ProcessingSettings(models.Model):
    pixel_size = models.PositiveIntegerField(
        "Размер пикселя", default=8, validators=[MinValueValidator(1), MaxValueValidator(32)]
    )
    colors = models.PositiveIntegerField(
        "Количество цветов", default=16, validators=[MinValueValidator(2), MaxValueValidator(64)]
    )
    brightness = models.IntegerField("Яркость", default=0, validators=[MinValueValidator(-100), MaxValueValidator(100)])
    contrast = models.IntegerField("Контрастность", default=0, validators=[MinValueValidator(-100), MaxValueValidator(100)])
    saturation = models.IntegerField("Насыщенность", default=0, validators=[MinValueValidator(-100), MaxValueValidator(100)])

    class Meta:
        abstract = True


class Preset(ProcessingSettings):
    name = models.CharField("Название", max_length=100)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True,
        verbose_name="Пользователь", related_name="pixel_presets"
    )

    class Meta:
        db_table = "presets"
        verbose_name = "Пресет"
        verbose_name_plural = "Пресеты"

    def __str__(self):
        return self.name


class History(ProcessingSettings):
    filename = models.CharField("Название файла", max_length=255)
    original = models.ImageField("Оригинал", upload_to="originals/")
    result = models.ImageField("Результат", upload_to="results/")
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name="Пользователь", related_name="pixel_history"
    )
    preset = models.ForeignKey(
        Preset, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Пресет"
    )
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        db_table = "history"
        ordering = ["-created_at"]
        verbose_name = "Преобразование"
        verbose_name_plural = "История преобразований"

    def __str__(self):
        return self.filename
