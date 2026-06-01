from base.base_page import BasePage
from time import sleep

class MainPage(BasePage):
    endpoint = None

    _PERSONAL_ACCOUNT_BUTTON_LOC = ("xpath", '//p[text()="Личный Кабинет"]')


    def go_to_login_page(self):
        """Переход на страницу авторизации"""
        self.click(self._PERSONAL_ACCOUNT_BUTTON_LOC)


    def check_authorized(self):
        """Проверка успешной авторизации"""
        success_url = "https://stellarburgers.education-services.ru/account/profile"
        self.go_to_login_page()

        # self.wait_loading_page("Stellar Burgers")
        sleep(0.3)

        self.check_url(success_url)
