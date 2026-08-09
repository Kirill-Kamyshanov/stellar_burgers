import random
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
import allure
import pytest
import datetime
from faker import Faker

from config.environments import Environment, environments, print_environment_info, test_users
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService


def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="dev", help="test environment: dev/stage")
    parser.addoption("--browser", action="store", default="chrome", help="chrome/firefox")
    parser.addoption("--headless", action="store_true", default=False, help="headless")
    parser.addoption("--user-type", default=None, help="dev_user/stage_user")


@pytest.fixture(scope="session")
def env_config(request: pytest.FixtureRequest):
    env = request.config.getoption("--env")
    return environments[Environment(env)]


def pytest_configure(config):
    env = config.getoption("--env")
    user_type = config.getoption("--user-type")
    browser = config.getoption("--browser")
    print_environment_info(env, browser,  user_type)


def create_browser(browser: str, headless: str = None):
    if browser == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-gpu")
        service = ChromeService(ChromeDriverManager().install())
        return webdriver.Chrome(options=options, service=service)

    elif browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        service = FirefoxService(GeckoDriverManager().install())
        return webdriver.Firefox(options=options, service=service)

    else:
        raise ValueError("Unsupported browser:", browser)


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")
    driver = create_browser(browser, headless=headless)
    yield driver
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            now = str(datetime.datetime.now())[:-7]
            allure.attach(driver.get_screenshot_as_png(), name=f"screenshot {now}",
                          attachment_type=allure.attachment_type.PNG)


# Тестовые данные

@pytest.fixture
def auth_creds(request, env_config) -> tuple[str, str]:
    """Возвращает данные для авторизации нужного юзера. По умолчанию берёт креды дефолтного юзера для окружения"""
    user_type = request.config.getoption("--user-type") or env_config.default_user
    email = test_users[user_type].email
    password = test_users[user_type].password
    return email, password


@pytest.fixture
def register_data() -> tuple[str, str, str]:
    """Возвращает валидные данные для регистрации юзера"""
    domains = ["@yandex.ru", "@mail.ru", "@gmail.com", "@yahoo.com"]
    fake = Faker()
    first_name, last_name = fake.first_name(), fake.last_name()
    name = f"{first_name} {last_name}"
    email = first_name.lower() + last_name.lower() + str(fake.random_digit()) + str(
        fake.random_int(min=100, max=999)) + random.choice(domains)
    password = fake.password()
    return name, email, password
