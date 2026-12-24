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

Проект рассчитан на локальную разработку. Для публикации нужны безопасные production-настройки, HTTPS и защищённое хранилище.## Первый запуск на Windows

### 1. Необходимые программы

Перед запуском установите:

- **Python 3.11 или новее** — https://www.python.org/downloads/
- **PostgreSQL** — https://www.postgresql.org/download/windows/
- **Git** — https://git-scm.com/downloads

При установке Python отметьте пункт `Add Python to PATH`.

### 2. Получение проекта

Откройте PowerShell и перейдите в каталог, где хотите разместить проект:

```powershell
git clone https://github.com/ktoyart/PixelForge.git
cd PixelForge
```

### 3. Создание виртуального окружения

В корневой папке проекта выполните:

```powershell
py -m venv .venv
```

Активируйте окружение:

```powershell
.\.venv\Scripts\Activate.ps1
```

Если PowerShell запрещает запуск скриптов, выполните:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Затем повторите активацию окружения.

### 4. Установка зависимостей

Установите необходимые библиотеки:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Настройка PostgreSQL

Убедитесь, что сервер PostgreSQL запущен.

Создайте базу данных с названием `pixelforge`.

Это можно сделать через pgAdmin 4:

1. Откройте pgAdmin 4.
2. Подключитесь к серверу PostgreSQL.
3. Откройте Databases.
4. Нажмите правой кнопкой мыши и выберите Create → Database.
5. Укажите имя `pixelforge` и сохраните.

Настройки подключения по умолчанию:

- База данных: `pixelforge`
- Пользователь: `postgres`
- Пароль: `root` (если переменная окружения не задана)
- Сервер: `127.0.0.1`
- Порт: `5432`

Если при установке PostgreSQL был задан другой пароль, укажите реальные реквизиты подключения через переменные окружения:

```powershell
$env:PIXELFORGE_DB_USER = "postgres"
$env:PIXELFORGE_DB_PASSWORD = "ваш_пароль"
$env:PIXELFORGE_DB_NAME = "pixelforge"
$env:PIXELFORGE_DB_HOST = "127.0.0.1"
$env:PIXELFORGE_DB_PORT = "5432"
```

Не сохраняйте реальные пароли в репозитории.

### 6. Запуск приложения

**Способ 1 — через START.bat**

В корневой папке проекта запустите файл:

```text
START.bat
```

**Способ 2 — через PowerShell**

Выполните:

```powershell
python start.py
```

При запуске автоматически применяются миграции базы данных и запускается локальный сервер Django.

### 7. Открытие приложения

После успешного запуска откройте браузер:

- Генератор: http://127.0.0.1:8000/
- История: http://127.0.0.1:8000/history/
- Пресеты: http://127.0.0.1:8000/presets/
- Панель администратора: http://127.0.0.1:8000/admin/

Для создания администратора выполните в отдельном терминале из корневой папки проекта:

```powershell
python backend\manage.py createsuperuser
```

### 8. Остановка приложения

Для остановки локального сервера нажмите `Ctrl + C` в окне PowerShell или закройте окно START.bat.
