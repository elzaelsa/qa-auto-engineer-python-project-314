# Тестирование канбан-доски с Selenium (Python)

[![hexlet-check](https://github.com/elzaelsa/qa-auto-engineer-python-project-314/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/elzaelsa/qa-auto-engineer-python-project-314/actions)

[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=elzaelsa_qa-auto-engineer-python-project-314&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=elzaelsa_qa-auto-engineer-python-project-314)

[![Coverage](https://sonarcloud.io/api/project_badges/measure?project=elzaelsa_qa-auto-engineer-python-project-314&metric=coverage)](https://sonarcloud.io/summary/new_code?id=elzaelsa_qa-auto-engineer-python-project-314)

[![Maintainability Rating](https://sonarcloud.io/api/project_badges/measure?project=elzaelsa_qa-auto-engineer-python-project-314&metric=sqale_rating)](https://sonarcloud.io/summary/new_code?id=elzaelsa_qa-auto-engineer-python-project-314)

Автотесты для веб-приложения «Task manager» (канбан-доска на react-admin): вход, задачи, статусы, метки и пользователи. Тесты написаны на Python с Selenium и pytest по паттерну Page Object.

Учебный проект Хекслета: https://ru.hexlet.io/programs/qa-auto-engineer-python

## Что проверяют тесты

- запуск приложения и вход/выход;
- задачи: доска с колонками и карточками, создание, редактирование, фильтры по исполнителю и статусу, перенос между колонками, удаление;
- статусы и метки: список, создание, редактирование, удаление, массовое удаление;
- пользователи: список, создание, редактирование, удаление, массовое удаление.

## Стек

- Python 3.10+
- Selenium
- pytest
- uv (управление зависимостями)
- Docker (запуск тестируемого приложения)
- Chrome

## Установка

```bash
git clone https://github.com/elzaelsa/qa-auto-engineer-python-project-314.git
cd qa-auto-engineer-python-project-314
uv sync
```

Нужны установленные Docker и Google Chrome.

## Использование

1. Запустите тестируемое приложение (оно будет доступно на http://localhost:5173):

   ```bash
   make start
   ```

2. В другом терминале запустите тесты:

   ```bash
   make test
   ```

   Адрес приложения берётся из переменной окружения `APP_BASE_URL`. По умолчанию `http://localhost:5173`; другой адрес задаётся так:

   ```bash
   APP_BASE_URL=http://localhost:8080 make test
   ```

Запуск отдельного файла или теста:

```bash
uv run pytest tests/test_tasks.py -v
uv run pytest tests/test_labels.py::test_create_label -v
```

