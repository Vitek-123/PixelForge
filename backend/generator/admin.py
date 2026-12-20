from django.contrib import admin

from .models import History, Preset

admin.site.site_header = "PixelForge - администрирование"
admin.site.site_title = "PixelForge"


@admin.register(History)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ("id", "filename", "pixel_size", "colors", "user", "created_at")
    list_filter = ("created_at", "preset")
    search_fields = ("filename",)
    readonly_fields = ("created_at",)


@admin.register(Preset)
class PresetAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "pixel_size", "colors", "brightness", "contrast", "saturation")
    search_fields = ("name",)
