# Frontend

Простые страницы Django Templates, HTML, CSS и небольшой JavaScript для
отображения выбранного файла и значений ползунков.

- templates/base.html - общая шапка.
- templates/index.html - генератор и предпросмотр.
- templates/history.html - история преобразований.
- templates/presets.html - список и форма создания пресетов.
- static/generator.js - предпросмотр, применение пресета и сброс настроек.
- static/style.css - общие стили.

Отдельный Node.js-сервер не нужен: Django отдаёт HTML и статику.
