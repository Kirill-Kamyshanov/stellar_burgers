from base.base_page import BasePage


class ForgotPasswordPage(BasePage):
    endpoint = "/forgot-password"

    _EMAIL_FIELD_LOC = ("xpath", '//label[text()="Email"]')

    def restore_password(self, text):
        """Восстановление пароля через email"""
        self.fill(self._EMAIL_FIELD_LOC, text)