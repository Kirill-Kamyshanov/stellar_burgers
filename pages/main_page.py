from base.base_page import BasePage
from time import sleep

class MainPage(BasePage):
    endpoint = None

    _PERSONAL_ACCOUNT_BUTTON_LOC = ("xpath", '//p[text()="Личный Кабинет"]')
    _LOGIN_BUTTON_LOC = ("xpath", '//button[text()="Войти в аккаунт"]')


    def go_to_login_page(self):
        """Переход на страницу авторизации для анрега / страницу профиля для рега через кнопку 'Личный кабинет'"""
        self.click(self._PERSONAL_ACCOUNT_BUTTON_LOC)

    def click_enter_acc_button(self):
        """Переход на страницу авторизации для анрега / страницу профиля для рега через кнопку 'Войти в аккаунт'"""
        self.click(self._LOGIN_BUTTON_LOC)



    def check_authorized(self):
        """Проверка успешной авторизации"""
        success_url = "https://stellarburgers.education-services.ru/account/profile"
        self.go_to_login_page()
        self.wait_visibility(("xpath", '//a[text()="Профиль"]'))
        self.check_url(success_url)


