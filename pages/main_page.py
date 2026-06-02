from base.base_page import BasePage
from time import sleep

class MainPage(BasePage):
    endpoint = None

    _LOGIN_BUTTON_LOC = ("xpath", '//button[text()="Войти в аккаунт"]')
    _CREATE_A_BURGER_TEXT_LOC = ("xpath", '//h1[text()="Соберите бургер"]')

    def click_enter_acc_button(self):
        """Переход на страницу авторизации для анрега / страницу профиля для рега через кнопку 'Войти в аккаунт'"""
        self.click(self._LOGIN_BUTTON_LOC)


    def check_authorized(self):
        """Проверка успешной авторизации"""
        self.go_to_login_page()
        self.wait_visibility(("xpath", '//a[text()="Профиль"]'))
        self.check_url("/account/profile")


    def check_main_page_opened(self):
        assert self.find_element(self._CREATE_A_BURGER_TEXT_LOC).is_displayed(), "Главная страница не открыта"


