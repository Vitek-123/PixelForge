from io import BytesIO
from pathlib import Path

from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.db.models import Q
from django.http import FileResponse, Http404, HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from PIL import Image, ImageEnhance, ImageOps

from .forms import GenerateForm, PresetForm
from .models import History, Preset


PARAMETERS = ("pixel_size", "colors", "brightness", "contrast", "saturation")
FORMATS = {"PNG": "png", "JPEG": "jpg", "WEBP": "webp"}


def history_for(user):
    if user.is_staff:
        return History.objects.all()
    if user.is_authenticated:
        return History.objects.filter(Q(user=user) | Q(user__isnull=True))
    return History.objects.filter(user__isnull=True)


def presets_for(user):
    if user.is_authenticated:
        return Preset.objects.filter(Q(user=user) | Q(user__isnull=True)).order_by("name", "id")
    return Preset.objects.filter(user__isnull=True).order_by("name", "id")


def settings_from(record):
    return {name: getattr(record, name) for name in PARAMETERS}


def generator(request):
    available = presets_for(request.user)
    initial = {}
    if request.method == "GET" and request.GET.get("preset"):
        try:
            preset_id = int(request.GET["preset"])
        except ValueError:
            raise Http404
        preset = get_object_or_404(available, pk=preset_id)
        initial = {**settings_from(preset), "preset": preset.pk}

    form = GenerateForm(request.POST or None, request.FILES or None, initial=initial, presets=available)
    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        upload = data["image"]
        with Image.open(upload) as source:
            image = ImageOps.exif_transpose(source).convert("RGB")
            image = ImageEnhance.Brightness(image).enhance(1 + data["brightness"] / 100)
            image = ImageEnhance.Contrast(image).enhance(1 + data["contrast"] / 100)
            image = ImageEnhance.Color(image).enhance(1 + data["saturation"] / 100)
            size = (
                max(1, image.width // data["pixel_size"]),
                max(1, image.height // data["pixel_size"]),
            )
            image = image.resize(size, Image.Resampling.BOX)
            image = image.quantize(colors=data["colors"])
            buffer = BytesIO()
            image.save(buffer, format="PNG")

        upload.seek(0)
        record = History(
            filename=upload.name,
            original=upload,
            user=request.user if request.user.is_authenticated else None,
            preset=data["preset"],
            **{name: data[name] for name in PARAMETERS},
        )
        record.result.save(Path(upload.name).stem + "_pixel.png", ContentFile(buffer.getvalue()), save=False)
        record.save()
        return redirect("result", record_id=record.pk)

    return render(request, "index.html", {"form": form, "presets": available})


def result(request, record_id):
    record = get_object_or_404(history_for(request.user), pk=record_id)
    available = presets_for(request.user)
    form = GenerateForm(initial={
        **settings_from(record), "preset": record.preset_id,
    }, presets=available)
    return render(request, "index.html", {"form": form, "record": record, "presets": available})


def history(request):
    return render(request, "history.html", {"records": history_for(request.user)})


def presets(request):
    initial = {}
    if request.GET.get("history"):
        try:
            record_id = int(request.GET["history"])
        except ValueError:
            raise Http404
        record = get_object_or_404(history_for(request.user), pk=record_id)
        initial = settings_from(record)

    form = PresetForm(request.POST or None, initial=initial)
    if request.method == "POST" and form.is_valid():
        preset = form.save(commit=False)
        preset.user = request.user if request.user.is_authenticated else None
        preset.save()
        return redirect("presets")

    return render(request, "presets.html", {"form": form, "presets": presets_for(request.user)})


@require_POST
def delete_preset(request, preset_id):
    preset = get_object_or_404(presets_for(request.user), pk=preset_id)
    preset.delete()
    return redirect("presets")


@require_POST
def export_png(request, record_id):
    record = get_object_or_404(history_for(request.user), pk=record_id)
    file_format = request.POST.get("format", "PNG")
    if file_format not in FORMATS:
        return HttpResponseBadRequest("Неподдерживаемый формат.")

    if not default_storage.exists(record.result.name):
        raise Http404("Файл не найден.")

    if file_format == "PNG":
        file = record.result.open("rb")
    else:
        with record.result.open("rb") as source_file:
            with Image.open(source_file) as image:
                file = BytesIO()
                image.convert("RGB").save(file, format=file_format)
                file.seek(0)

    filename = Path(record.filename).stem + "_pixel." + FORMATS[file_format]
    response = FileResponse(file, as_attachment=True, filename=filename)
    response["Cache-Control"] = "private, no-store"
    return response


def image_file(request, file_name):
    # Старые изображения с владельцем остаются доступны только ему и администратору.
    records = history_for(request.user).filter(Q(original=file_name) | Q(result=file_name))
    if not records.exists() or not default_storage.exists(file_name):
        raise Http404
    with default_storage.open(file_name, "rb") as file:
        with Image.open(file) as image:
            content_type = Image.MIME.get(image.format, "application/octet-stream")
    response = FileResponse(default_storage.open(file_name, "rb"), content_type=content_type)
    response["X-Content-Type-Options"] = "nosniff"
    response["Cache-Control"] = "private, no-store"
    return response
