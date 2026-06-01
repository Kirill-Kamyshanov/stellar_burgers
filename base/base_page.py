from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class BasePage:
    host = "https://stellarburgers.education-services.ru"
    endpoint = None

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)


    def open(self):
        """Открытие страницы"""
        if self.endpoint:
            self.driver.get(f"{self.host}/{self.endpoint.lstrip('/')}")
        else:
            self.driver.get(f"{self.host}")

    def find_element(self, locator: tuple) -> WebElement:
        """Поиск веб-элемента с явным ожиданием видимости"""
        return self.wait.until(EC.presence_of_element_located(*locator))

    def fill(self, locator: tuple, text: str):
        """Заполнение текстового поля. Поиск с явным ожиданием отображения и предварительная очистка текста"""
        field = self.wait.until(EC.presence_of_element_located(locator))
        field.clear()
        field.send_keys(text)

    def click(self, locator: tuple):
        """Клик по элементу с явным ожиданием кликабельности"""
        elem = self.wait.until(EC.element_to_be_clickable(locator))
        elem.click()

    def check_url(self, url: str):
        """Проверка соответствия открытой страницы ожидаемой"""
        assert self.driver.current_url == url, f"Ожидался url={url}, но открыт {self.driver.current_url}"


    def wait_loading_page(self, title: str):
        self.wait.until(EC.title_is(title))




