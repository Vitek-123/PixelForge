from django import forms
from .models import Preset


class GenerateForm(forms.Form):
    image = forms.ImageField(label="Изображение")
    preset = forms.ModelChoiceField(label="Пресет", queryset=Preset.objects.none(), required=False)
    pixel_size = forms.IntegerField(label="Размер пикселя", min_value=1, max_value=32, initial=8)
    colors = forms.IntegerField(label="Количество цветов", min_value=2, max_value=64, initial=16)
    brightness = forms.IntegerField(label="Яркость", min_value=-100, max_value=100, initial=0)
    contrast = forms.IntegerField(label="Контрастность", min_value=-100, max_value=100, initial=0)
    saturation = forms.IntegerField(label="Насыщенность", min_value=-100, max_value=100, initial=0)

    def __init__(self, *args, presets=None, **kwargs):
        super().__init__(*args, **kwargs)
        if presets is not None:
            self.fields["preset"].queryset = presets
        for name, field in self.fields.items():
            if name not in ("image", "preset"):
                field.widget = forms.NumberInput(attrs={
                    "type": "range", "min": field.min_value, "max": field.max_value,
                    "oninput": "this.nextElementSibling.value = this.value",
                })
        self.fields["image"].widget.attrs["accept"] = "image/png,image/jpeg,image/webp,image/bmp"

    def clean_image(self):
        image = self.cleaned_data["image"]
        if image.image.format not in ("PNG", "JPEG", "WEBP", "BMP"):
            raise forms.ValidationError("Поддерживаются только PNG, JPEG, WEBP и BMP.")
        if image.size > 10 * 1024 * 1024:
            raise forms.ValidationError("Файл должен быть не больше 10 МБ.")
        if image.image.width > 4096 or image.image.height > 4096:
            raise forms.ValidationError("Максимальный размер - 4096 × 4096.")
        return image

    

class PresetForm(forms.ModelForm):
    class Meta:
        model = Preset
        fields = ["name", "pixel_size", "colors", "brightness", "contrast", "saturation"]
