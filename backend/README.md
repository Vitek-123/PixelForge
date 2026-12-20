# Backend

Django получает изображение и параметры через HTML-форму. Pillow уменьшает размер,
ограничивает палитру и сохраняет PNG. Django ORM записывает параметры и пути к
изображению в PostgreSQL. Файлы располагаются в backend/media.

- config/ - настройки, URL, WSGI.
- generator/models.py - модели History и Preset.
- generator/forms.py - проверка загруженных файлов и параметров.
- generator/views.py - обработка запросов и генерация изображения.
- generator/admin.py - управление данными через Django Admin.
- generator/migrations/ - версия структуры базы данных.

Запуск из корня: python start.py.

Автоматические тесты запускаются из корня проекта:
```bash
python backend/manage.py test generator
```
PostgreSQL должен быть запущен, а роль подключения должна иметь право
создания тестовой базы.
