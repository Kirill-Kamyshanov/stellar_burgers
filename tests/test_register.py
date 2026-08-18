import allure
import pytest

from base.base_test import BaseTest


@pytest.mark.regression
@allure.feature("Register")
class TestRegister(BaseTest):
    @allure.title("Успешная регистрация")
    @pytest.mark.smoke
    def test_registration_success(self, register_data: tuple[str, str, str]):
        """Успешная регистрация"""
        with allure.step("Регистрация"):
            self.register_page.open()
            self.register_page.register_user(*register_data)
        with allure.step("Проверка регистрации"):
            self.login_page.wait_url_changes("/login")
            self.login_page.login(*(register_data[1:]))
            self.main_page.check_authorized()

    @allure.title("Попытка регистрации с пустым значением поля 'Имя'")
    def test_registration_negative_by_name(self, register_data: tuple[str, str, str]):
        """Попытка регистрации с пустым значением поля 'Имя'.
        Ошибка не отображается, поэтому проверяется по элементу на странице регистрации.
        На реальном проекте я бы поднял вопрос о добавлении всплывающей ошибки и временно навесил бы sleep(0.5)
        """
        with allure.step("Регистрация"):
            self.register_page.open()
            self.register_page.register_user("", *register_data[1:])
        with allure.step("Проверка, что регистрация не прошла"):
            self.register_page.check_register_page_opened()

    @allure.title("Попытка регистрации с невалидным форматом эл. почты")
    @pytest.mark.parametrize("email", ["domoded@mailru", "domodedya.ru", "@gmail.com", "domoded@.ru", ""])
    def test_registration_negative_by_email(self, register_data: tuple[str, str, str], email: str):
        """Попытка регистрации с невалидным форматом эл. почты
        Ошибка не отображается, поэтому проверяется по элементу на странице регистрации.
        На реальном проекте я бы поднял вопрос о добавлении всплывающей ошибки и временно навесил бы sleep(0.5)
        """
        with allure.step("Регистрация"):
            name, password = register_data[0], register_data[-1]
            self.register_page.open()
            self.register_page.register_user(name, email, password)
        with allure.step("Проверка, что регистрация не прошла"):
            self.register_page.check_register_page_opened()

    @allure.title("Попытка регистрации с заполнением пароля менее 6 символов")
    @pytest.mark.parametrize("password", ["12345", "abcde"])
    def test_registration_negative_by_password(self, password: str, register_data: tuple[str, str, str]):
        """Попытка регистрации с заполнением пароля менее 6 символов. Проверяется по всплывающей ошибке"""
        with allure.step("Регистрация"):
            name, email = register_data[0], register_data[1]
            self.register_page.open()
            self.register_page.register_user(name, email, password)
        with allure.step("Проверка, что регистрация не прошла"):
            self.register_page.assert_element_located(("xpath", '//p[text()="Некорректный пароль"]'))
