# Stellar Burgers UI Test Framework

Фреймворк для автоматизированного тестирования сервиса [Stellar Burgers](https://stellarburgers.education-services.ru/).
Построен на **Selenium WebDriver** с использованием **pytest** и **Allure** для отчётности.

---
## 📦 Локальный запуск тестов в IDE

#### 1. Подготовка окружения и установка зависимостей 
```bash
.\.venv\Scripts\activate - шаг 1. Активация виртуального окружения. Выполнять в корне проекта
uv sync - шаг 2. Установка зависимостей
pre-commit install - шаг 3. Скачивание хуков для применения конфигурации линтера к каждому коммиту. Новый код будет гарантированно форматирован согласно стандартам проекта
```

#### 2. Запуск тестов
```bash
# Запуск в выбранном окружении (dev / stage)
pytest --env=dev

# Запуск в выбранном браузере (chromium / firefox / webkit)
pytest --browser=firefox

# Запуск в headless-режиме (без графического интерфейса)
pytest --headless

# Запуск с использованием данных определённого юзера
pytest --user-type=dev_user
```
Перечисленные выше флаги можно комбинировать


## Запуск тестов в Docker-контейнерах:

```
docker-compose --profile chrome  up --build - первоначальная сборка и запуск тестов. Выполнять при запусках после изменений в коде

docker-compose --profile chrome run tests_chrome - дальнейший запуск тестов на определённом браузере
docker-compose --profile firefox run tests_firefox

docker-compose --profile chrome run tests_chrome -m smoke - запуск маркированных тестов на определённом браузере

docker-compose --profile chrome run tests_chrome --env stage - запуск тестов на определённом окружении
```

### Получение доступа к allure-отчёту
пример отчёта:
![img.png](report_example.png)
```
allure serve # просмотр на локальном сервере
allure generate -c allure-results -o allure-report allure-results # генерация файлов с отчётами
```

## Запуск тестов в CI/CD Pipeline
CI/CD Pipeline автоматически запускает тесты при PR в ветку 'main' и при каждом push, генерирует Allure-отчёт и публикует его на GitHub Pages. 
Отчёт доступен даже при падении тестов.