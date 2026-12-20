# QA Bookings API Tests

Учебный проект автоматизации API для стенда **QA Bookings v3**.

Сейчас здесь только список библиотек. Сам проект мы напишем на уроке: файл за файлом, тест за тестом.

## Перед началом

1. Стенд запущен: `docker compose up -d` в папке `qa-bookings-advanced`.
2. Открываются http://localhost:8080 (Web UI) и http://localhost:8080/api-docs (Swagger UI).

Подробная подготовка — `SETUP_WINDOWS.md` или `SETUP_MACOS.md`.

## Установка (один раз)

| Шаг | Windows (PowerShell) | macOS (Terminal) |
|---|---|---|
| папка проекта | `cd C:\qa\qa-bookings-api-tests` | `cd ~/qa/qa-bookings-api-tests` |
| создать окружение | `python -m venv .venv` | `python3 -m venv .venv` |
| включить окружение | `.\.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |
| установить библиотеки | `python -m pip install -r requirements.txt` | `python -m pip install -r requirements.txt` |

PyCharm: File → Open → эта папка; интерпретатор проекта — `.venv\Scripts\python.exe` (Windows) или `.venv/bin/python` (macOS).

## Запуск тестов (из корня проекта)

| Что запускаем | Команда |
|---|---|
| все тесты | `python -m pytest` |
| один файл | `python -m pytest tests/test_auth.py` |
| один тест | `python -m pytest tests/test_auth.py::test_admin_login_success` |

Другой адрес стенда (с части 6 урока):

| Система | Включить | Вернуть 8080 |
|---|---|---|
| Windows PowerShell | `$env:BASE_URL="http://localhost:8082"` | `Remove-Item Env:BASE_URL` |
| macOS | `export BASE_URL=http://localhost:8082` | `unset BASE_URL` |
