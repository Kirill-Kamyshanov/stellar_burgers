from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:
    host = "https://stellarburgers.education-services.ru"
    endpoint = None

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.action = ActionChains(self.driver)


    def open(self):
        """Открытие страницы"""
        if self.endpoint:
            self.driver.get(f"{self.host}/{self.endpoint.lstrip('/')}")
        else:
            self.driver.get(f"{self.host}")

    def find_element(self, locator: tuple) -> WebElement:
        """Поиск веб-элемента с явным ожиданием видимости"""
        return self.wait.until(EC.presence_of_element_located(locator))

    def assert_element_located(self, locator: tuple):
        assert self.find_element(locator).is_displayed(), f"Ожидаемый элемент не отображается"

    def fill(self, locator: tuple, text: str):
        """Заполнение текстового поля. Поиск с явным ожиданием отображения и предварительная очистка текста"""
        field = self.wait.until(EC.element_to_be_clickable(locator))
        field.clear()
        field.send_keys(text)

    def click(self, locator: tuple):
        """Клик по элементу с явным ожиданием кликабельности"""
        elem = self.wait.until(EC.element_to_be_clickable(locator))
        elem.click()

    def check_url(self, url: str):
        """Проверка соответствия открытой страницы ожидаемой"""
        url = url if url.startswith(self.host) else f"{self.host}{url}"
        assert self.driver.current_url == url, f"Ожидался url={url}, но открыт {self.driver.current_url}"

    def wait_visibility(self, locator: tuple):
        """Ожидание видимости локатора"""
        self.wait.until(EC.visibility_of_element_located(locator))

    def wait_url_changes(self, path_fragment):
        self.wait.until(EC.url_contains(path_fragment))

    def scroll_to_bottom(self):
        """Прокрутка страницы вниз до конца"""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_to_top(self):
        """Прокрутка страницы вверх до конца"""
        self.driver.execute_script("window.scrollTo(0, 0);")

    def scroll_by(self, x: int ,y: int):
        """Прокрутка страницы на нужное число пикселей"""
        self.driver.execute_script(f"window.scrollBy({x}, {y});")

    def scroll_to_element(self, locator: tuple):
        """Прокрутка страницы до видимости элемента + 500 пикселей вниз для видимости пространства под ним"""
        element = self.find_element(locator)
        self.action.scroll_to_element(element).perform()
        self.scroll_by(0, 500)
