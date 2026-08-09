Фреймворк по тестированию сервиса Stellar Burgers
https://stellarburgers.education-services.ru/  
Построен на Selenium

### Запуск тестов в Docker-контейнерах:
```
docker-compose --profile chrome  up --build - первоначальная сборка и запуск тестов

docker-compose --profile chrome run tests_chrome - дальнейший запуск тестов на определённом браузере
docker-compose --profile firefox run tests_firefox

docker-compose --profile chrome run tests_chrome -m smoke - запуск тестов по маркеру на определённом браузере
```