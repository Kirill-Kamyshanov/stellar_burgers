import allure

from base.base_page import BasePage


class ForgotPasswordPage(BasePage):
    endpoint = "/forgot-password"

    _EMAIL_FIELD_LOC = ("css selector", '[name="name"]')
    _RESTORE_BUTTON_LOC = ("xpath", '//button[text()="Восстановить"]')
    _REMEMBERED_PASSWORD_BUTTON_LOC = ("xpath", '//a[text()="Войти"]')

    @allure.step("Нажатие на кнопку 'Войти' для перехода к странице логина")
    def click_remembered_password(self):
        """Нажатие на кнопку 'Войти' для перехода к странице логина"""
        self.click(self._REMEMBERED_PASSWORD_BUTTON_LOC)
