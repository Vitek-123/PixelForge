from io import BytesIO
from tempfile import TemporaryDirectory

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from PIL import Image

from .models import History, Preset


class GeneratorTests(TestCase):
    def setUp(self):
        media = TemporaryDirectory()
        self.addCleanup(media.cleanup)
        self.settings_override = self.settings(MEDIA_ROOT=media.name)
        self.settings_override.enable()
        self.addCleanup(self.settings_override.disable)

    def test_guest_generation_history_and_download(self):
        self.assertEqual(self.client.get(reverse("generator")).status_code, 200)
        data = BytesIO()
        Image.new("RGB", (64, 48), "red").save(data, format="PNG")
        upload = SimpleUploadedFile("test.png", data.getvalue(), content_type="image/png")
        response = self.client.post(reverse("generator"), {
            "image": upload,
            "pixel_size": 8,
            "colors": 16,
            "brightness": 0,
            "contrast": 0,
            "saturation": 0,
        })
        record = History.objects.get()
        self.assertIsNone(record.user)
        self.assertRedirects(response, reverse("result", args=[record.pk]))
        with Image.open(record.result.path) as result:
            self.assertEqual(result.size, (8, 6))

        self.assertContains(self.client.get(reverse("history")), "test.png")
        for file_format in ("PNG", "JPEG", "WEBP"):
            response = self.client.post(reverse("export", args=[record.pk]), {"format": file_format})
            self.assertEqual(response.status_code, 200)
            data = BytesIO(b"".join(response.streaming_content))
            response.close()
            with Image.open(data) as image:
                self.assertEqual(image.format, file_format)

        response = self.client.get(record.result.url)
        self.assertEqual(response.status_code, 200)
        response.close()

        # Старые привязанные к аккаунтам изображения не становятся публичными.
        owner = get_user_model().objects.create_user(username="old-user", password="old-pass-12345")
        record.user = owner
        record.save()
        self.assertEqual(self.client.get(reverse("result", args=[record.pk])).status_code, 404)
        self.assertEqual(self.client.get(record.result.url).status_code, 404)
        self.assertEqual(self.client.post(reverse("export", args=[record.pk])).status_code, 404)
        self.assertNotContains(self.client.get(reverse("history")), "test.png")

    def test_invalid_upload_does_not_create_history(self):
        response = self.client.post(reverse("generator"), {
            "image": SimpleUploadedFile("test.png", b"not an image", content_type="image/png"),
            "pixel_size": 8, "colors": 16, "brightness": 0, "contrast": 0, "saturation": 0,
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(History.objects.exists())

    def test_guest_presets(self):
        response = self.client.post(reverse("presets"), {
            "name": "Retro", "pixel_size": 12, "colors": 8,
            "brightness": 20, "contrast": -10, "saturation": 5,
        })
        self.assertRedirects(response, reverse("presets"))
        preset = Preset.objects.get(name="Retro")
        self.assertIsNone(preset.user)
        response = self.client.get(reverse("generator"), {"preset": preset.pk})
        self.assertEqual(response.context["form"].initial["pixel_size"], 12)
        self.assertContains(response, "Retro")
        self.assertRedirects(self.client.post(reverse("delete_preset", args=[preset.pk])), reverse("presets"))
        self.assertFalse(Preset.objects.filter(pk=preset.pk).exists())

    def test_admin_requires_login(self):
        self.assertEqual(self.client.get("/admin/").status_code, 302)
        self.assertEqual(self.client.get("/login/").status_code, 404)
        self.assertEqual(self.client.get("/register/").status_code, 404)
        self.assertEqual(self.client.get("/exports/").status_code, 404)
