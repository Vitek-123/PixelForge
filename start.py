"""Запуск PixelForge из корневой папки проекта."""
from pathlib import Path
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
BACKEND = ROOT / "backend"
VENV_PYTHON = ROOT / ".venv" / (
    "Scripts/python.exe" if os.name == "nt" else "bin/python"
)
PYTHON = str(VENV_PYTHON if VENV_PYTHON.exists() else Path(sys.executable))


def main():
    if subprocess.call([PYTHON, "-c", "import django, psycopg, PIL"]) != 0:
        print("Сначала установите зависимости:")
        print(f'"{PYTHON}" -m pip install -r "{ROOT / "requirements.txt"}"')
        return 1

    print("Применяем миграции PostgreSQL...", flush=True)
    if subprocess.call([PYTHON, "manage.py", "migrate"], cwd=BACKEND) != 0:
        print("Проверьте запуск PostgreSQL, наличие базы pixelforge и параметры подключения.")
        return 1

    print("Генератор: http://127.0.0.1:8000/", flush=True)
    print("Админка: http://127.0.0.1:8000/admin/", flush=True)
    return subprocess.call([PYTHON, "manage.py", "runserver"], cwd=BACKEND)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nСервер остановлен.")
