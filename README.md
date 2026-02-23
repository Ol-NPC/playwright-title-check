# Проверка заголовка страницы Playwright (pytest + pytest-playwright)

![CI Status](https://github.com/Ol-NPC/playwright-title-check/actions/workflows/playwright.yml/badge.svg)

## Описание

Автотест проверяет корректность заголовка страницы https://playwright.dev/.

- открывает страницу
- проверяет, что заголовок страницы (`title`) строго соответствует ожидаемому значению
- запускается минимум в 2 браузерах (реализовано в 3: Chromium, Firefox, WebKit)

---

## Используемый стек

- Python 3.12 (CI)
- pytest 8.4.1
- pytest-playwright 0.7.1
- Playwright 1.55.0
- GitHub Actions (CI)

---

## Структура проекта

```

playwright-title-check/
├── .github/workflows/playwright.yml # CI workflow
├── tests/
│ └── test_title.py # Тест проверки заголовка
├── requirements.txt # Зависимости
├── pytest.ini # Конфигурация pytest
└── .gitignore
```

---

## Локальный запуск

### 1. Клонировать репозиторий

```
git clone https://github.com/Ol-NPC/playwright-title-check.git
cd playwright-title-check
```

### 2. Создать виртуальное окружение

```
python -m venv .venv
```

Активация (Windows PowerShell):

```
.\.venv\Scripts\Activate.ps1
```

### 3. Установить зависимости

```
pip install -r requirements.txt
```

### 4. Установить браузеры Playwright

```
python -m playwright install
```

### 5. Запуск тестов

Chromium:
```
pytest --browser chromium
```

Firefox:
```
pytest --browser firefox
```

WebKit:
```
pytest --browser webkit
```

---

## Автоматический запуск (CI)

При каждом push в ветку `main` автоматически запускается GitHub Actions workflow:

- выполняется установка зависимостей
- скачиваются браузеры Playwright
- тест прогоняется в 3 браузерах (matrix strategy)

Статус выполнения отображается во вкладке Actions и через badge в README.

---

## Ожидаемый результат

Тест успешно проходит в:

- Chromium
- Firefox
- WebKit

```
1 passed
```

---
