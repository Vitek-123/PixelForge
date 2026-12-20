// Предпросмотр загруженного файла.
const input = document.getElementById("id_image");
let previewUrl = null;
input.addEventListener("change", function () {
    if (!input.files.length) {
        return;
    }
    if (previewUrl) {
        URL.revokeObjectURL(previewUrl);
    }
    const image = document.getElementById("original");
    previewUrl = URL.createObjectURL(input.files[0]);
    image.src = previewUrl;
    image.hidden = false;
    document.getElementById("empty-original").hidden = true;
    const result = document.getElementById("result-image");
    if (result) {
        result.hidden = true;
    }
    document.getElementById("empty-result").hidden = false;
    const exportForm = document.getElementById("export-form");
    if (exportForm) {
        exportForm.hidden = true;
    }
    const filename = document.getElementById("result-filename");
    if (filename) {
        filename.hidden = true;
    }
});

// Применение значений выбранного пресета.
document.getElementById("id_preset").addEventListener("change", function () {
    const option = this.selectedOptions[0];
    if (!option.value) {
        return;
    }
    const values = {
        pixel_size: option.dataset.pixelSize,
        colors: option.dataset.colors,
        brightness: option.dataset.brightness,
        contrast: option.dataset.contrast,
        saturation: option.dataset.saturation
    };
    for (const [name, value] of Object.entries(values)) {
        const field = document.getElementById("id_" + name);
        field.value = value;
        field.nextElementSibling.value = value;
    }
});

// Возвращение параметров к исходным значениям.
document.getElementById("reset-settings").addEventListener("click", function () {
    document.getElementById("id_preset").value = "";
    const defaults = {
        pixel_size: 8,
        colors: 16,
        brightness: 0,
        contrast: 0,
        saturation: 0
    };
    for (const [name, value] of Object.entries(defaults)) {
        const field = document.getElementById("id_" + name);
        field.value = value;
        field.nextElementSibling.value = value;
    }
});
