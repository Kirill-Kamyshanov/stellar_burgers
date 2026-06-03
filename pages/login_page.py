from base.base_page import BasePage
import allure

class LoginPage(BasePage):
    endpoint = "/login"
    _ENTER_TITLE_LOC = ("xpath", '//h2[text()="Вход"]')
    _RESTORE_PASSWORD_BUTTON_LOC = ("xpath", '//a[text()="Восстановить пароль"]')

    # Форма авторизации
    _EMAIL_FIELD_LOC = ("css selector", '[name="name"]')
    _PASSWORD_FIELD_LOC = ("css selector", '[name="Пароль"]')
    _SUBMIT_BUTTON_LOC = ("xpath", '//button[text()="Войти"]')



    @allure.step("Авторизация")
    def login(self, email: str, password: str):
        """Авторизация"""
        self.fill(self._EMAIL_FIELD_LOC, email)
        self.fill(self._PASSWORD_FIELD_LOC, password)
        self.click(self._SUBMIT_BUTTON_LOC)


    @allure.step("Переход на экран восстановления пароля")
    def click_restore_password_button(self):
        """Переход на экран восстановления пароля"""
        self.find_element(self._RESTORE_PASSWORD_BUTTON_LOC).click()


    @allure.step("Проверка текущей страницы логина")
    def check_login_page_opened(self):
        """Проверка текущей страницы логина"""
        assert self.find_element(self._ENTER_TITLE_LOC).is_displayed(), "Страница логина не открыта"

