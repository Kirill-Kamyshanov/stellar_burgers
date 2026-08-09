# Stellar Burgers UI Test Framework

Фреймворк для автоматизированного тестирования сервиса [Stellar Burgers](https://stellarburgers.education-services.ru/).
Построен на **Selenium WebDriver** с использованием **pytest** и **Allure** для отчётности.

---

### Запуск тестов в Docker-контейнерах:

```
docker-compose --profile chrome  up --build - первоначальная сборка и запуск тестов. Выполнять при запусках после изменений в коде

docker-compose --profile chrome run tests_chrome - дальнейший запуск тестов на определённом браузере
docker-compose --profile firefox run tests_firefox

docker-compose --profile chrome run tests_chrome -m smoke - запуск маркированных тестов на определённом браузере

docker-compose --profile chrome run tests_chrome --env stage - запуск тестов на определённом окружении
```

### Получение доступа к allure-отчёту

```
allure serve # просмотр на локальном сервере
allure generate -c allure-results -o allure-report allure-results # генерация файлов с отчётами
```