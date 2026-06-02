from time import sleep

from base.base_page import BasePage


class LoginPage(BasePage):
    endpoint = "/login"

    _EMAIL_FIELD_LOC = ("css selector", '[name="name"]')
    _PASSWORD_FIELD_LOC = ("css selector", '[name="Пароль"]')
    _SUBMIT_BUTTON_LOC = ("xpath", '//button[text()="Войти"]')
    _RESTORE_PASSWORD_BUTTON_LOC = ("xpath", '//a[text()="Восстановить пароль"]')


    def login(self, email, password):
        """Авторизация"""
        self.fill(self._EMAIL_FIELD_LOC, email)
        self.fill(self._PASSWORD_FIELD_LOC, password)
        self.click(self._SUBMIT_BUTTON_LOC)


    def click_restore_password_button(self):
        """Переход на экран восстановления пароля"""
        self.find_element(self._RESTORE_PASSWORD_BUTTON_LOC).click()


    def check_login_page_opened(self):
        """Проверка текущей страницы логина"""

