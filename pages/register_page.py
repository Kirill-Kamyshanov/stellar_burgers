from base.base_page import BasePage


class RegisterPage(BasePage):
    endpoint = '/register'

    _LOGIN_BUTTON_LOC = ("xpath", '//a[text()="Войти"]')


    def go_to_login_page(self):
        """Переход на страницу авторизации"""
        self.find_element(self._LOGIN_BUTTON_LOC).click()