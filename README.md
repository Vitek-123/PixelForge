# PixelForge

Приложение для преобразования фотографий в пиксельные изображения. Пользователь загружает изображение, настраивает размер пикселя, число цветов, яркость, контрастность и насыщенность. Результат можно скачать в PNG, JPEG или WEBP и открыть в истории. Регистрация не требуется; наборы настроек сохраняются в общей библиотеке пресетов.

## Технологии

- Frontend: HTML, CSS, JavaScript, Django Templates.
- Backend: Python, Django, Pillow.
- База данных: PostgreSQL, Django ORM.
- Администрирование: Django Admin.

## Структура

```text
PixelForge/
├── frontend/
│   ├── templates/      HTML-страницы
│   └── static/         CSS
├── backend/
│   ├── config/         Настройки Django
│   ├── generator/      Логика, модели, админка, миграции
│   └── manage.py
├── database/
│   ├── init.sql        Создание базы
│   └── README.md       Описание таблиц
├── docs/               Документация проекта
├── legacy/             Предыдущая версия PyQt6
├── requirements.txt
├── start.py
└── START.bat
```

## Первый запуск на macOS

Установите и запустите PostgreSQL через Homebrew:

```bash
brew install postgresql@17
brew services start postgresql@17
"$(brew --prefix postgresql@17)/bin/createdb" pixelforge
```

Если база уже существует, пропустите createdb.

В корневой папке проекта:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python start.py
```

Скрипт применяет миграции и запускает Django. Для создания администратора
в другом терминале из корня проекта:

```bash
source .venv/bin/activate
python backend/manage.py createsuperuser
```

На Windows: создайте окружение `.venv`, установите зависимости, создайте
базу в PostgreSQL, затем запустите START.bat или python start.py.

## Адреса

- Генератор: http://127.0.0.1:8000/
- История: http://127.0.0.1:8000/history/
- Пресеты: http://127.0.0.1:8000/presets/
- Панель: http://127.0.0.1:8000/admin/

## Подключение PostgreSQL

По умолчанию: база pixelforge, хост 127.0.0.1, порт 5432, логин текущего
пользователя ОС. Если используются другие реквизиты, задайте переменные
окружения PIXELFORGE_DB_USER, PIXELFORGE_DB_PASSWORD, PIXELFORGE_DB_NAME,
PIXELFORGE_DB_HOST, PIXELFORGE_DB_PORT. Не сохраняйте реальные пароли в репозитории.

Таблицы создаются миграциями Django, вручную дублировать их через SQL не нужно.
Преобразования и общие пресеты доступны без регистрации. Django Admin требует входа и управляет пользователями, историей и пресетами. Старые записи с владельцем не становятся публичными. Скачивание изображений не записывается в отдельную таблицу.

Проект рассчитан на локальную разработку. Для публикации нужны безопасные production-настройки, HTTPS и защищённое хранилище.
