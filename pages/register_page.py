import allure

from base.base_page import BasePage


class RegisterPage(BasePage):
    endpoint = "/register"

    _LOGIN_BUTTON_LOC = ("xpath", '//a[text()="Войти"]')
    # Форма регистрации
    _NAME_FIELD_LOC = ("xpath", '(//input[@name="name"])[1]')
    _EMAIL_FIELD_LOC = ("xpath", '(//input[@name="name"])[2]')
    _PASSWORD_FIELD_LOC = ("css selector", '[name="Пароль"]')
    _SUBMIT_BUTTON_LOC = ("xpath", '//button[text()="Зарегистрироваться"]')
    # Заголовок страницы
    _REGISTER_TITLE_LOC = ("xpath", '//h2[text()="Регистрация"]')

    @allure.step("Переход на страницу авторизации")
    def click_at_personal_account_button(self):
        """Переход на страницу авторизации"""
        self.find_element(self._LOGIN_BUTTON_LOC).click()

    @allure.step("Регистрация юзера")
    def register_user(self, name: str, email: str, password: str):
        """Регистрация юзера. После регистрации открывается страница логина"""
        self.fill(self._NAME_FIELD_LOC, name)
        self.fill(self._EMAIL_FIELD_LOC, email)
        self.fill(self._PASSWORD_FIELD_LOC, password)
        self.click(self._SUBMIT_BUTTON_LOC)

    @allure.step("Проверка, что открыта страница регистрации")
    def check_register_page_opened(self):
        """Проверка, что открыта страница регистрации"""
        assert self.find_element(self._REGISTER_TITLE_LOC).is_displayed(), "Страница регистрации не открыта"
