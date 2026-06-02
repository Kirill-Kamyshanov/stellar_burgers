from base.base_page import BasePage
from time import sleep

class RegisterPage(BasePage):
    endpoint = '/register'

    _LOGIN_BUTTON_LOC = ("xpath", '//a[text()="Войти"]')
    # Форма регистрации
    _NAME_FIELD_LOC = ("xpath", '(//input[@name="name"])[1]')
    _EMAIL_FIELD_LOC = ("xpath", '(//input[@name="name"])[2]')
    _PASSWORD_FIELD_LOC = ("css selector", '[name="Пароль"]')
    _SUBMIT_BUTTON_LOC = ("xpath", '//button[text()="Зарегистрироваться"]')


    def go_to_login_page(self):
        """Переход на страницу авторизации"""
        self.find_element(self._LOGIN_BUTTON_LOC).click()


    def register_user(self, name: str, email: str, password: str):
        """Регистрация юзера. После регистрации открывается страница логина"""
        self.fill(self._NAME_FIELD_LOC, name)
        self.fill(self._EMAIL_FIELD_LOC, email)
        self.fill(self._PASSWORD_FIELD_LOC, password)
        self.click(self._SUBMIT_BUTTON_LOC)
