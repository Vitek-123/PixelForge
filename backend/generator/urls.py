from django.urls import path
from . import views

urlpatterns = [
    path("", views.generator, name="generator"),
    path("history/", views.history, name="history"),
    path("result/<int:record_id>/", views.result, name="result"),
    path("presets/", views.presets, name="presets"),
    path("presets/<int:preset_id>/delete/", views.delete_preset, name="delete_preset"),
    path("export/<int:record_id>/", views.export_png, name="export"),
    path("media/<path:file_name>", views.image_file, name="image_file"),
]
