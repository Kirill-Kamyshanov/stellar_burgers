from base.base_page import BasePage
from conftest import env_config


class LoginPage(BasePage):
    endpoint = "/login"

    _EMAIL_FIELD_LOC = ("css selector", '[name="name"]')
    _PASSWORD_FIELD_LOC = ("css selector", '[name="Пароль"]')
    _SUBMIT_BUTTON_LOC = ("xpath", '//button[text()="Войти"]')

    def login(self, email, password):
        """Авторизация"""
        self.fill(self._EMAIL_FIELD_LOC, email)
        self.fill(self._PASSWORD_FIELD_LOC, password)
        self.click(self._SUBMIT_BUTTON_LOC)

