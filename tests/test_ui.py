import pytest
import allure
from base.base_test import BaseTest


@allure.feature("Auth")
class TestsAuth(BaseTest):

    @allure.title("Авторизация через кнопку 'Войти в аккаунт' на главной странице")
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_auth_from_main_page_by_enter_acc_button(self, auth_creds: tuple[str, str]):
        """Авторизация через кнопку "Войти в аккаунт" на главной странице"""
        with allure.step("Авторизация"):
            self.main_page.open()
            self.main_page.click_enter_acc_button()
            self.login_page.login(*auth_creds)
        with allure.step("Проверка авторизации"):
            self.main_page.check_authorized()

    @allure.title("Авторизация через кнопку 'Личный кабинет' на главной странице")
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_auth_from_main_page_by_login_button(self, auth_creds: tuple[str, str]):
        """Авторизация через кнопку "Личный кабинет" на главной странице"""
        with allure.step("Авторизация"):
            self.main_page.open()
            self.main_page.click_at_personal_account_button()
            self.login_page.login(*auth_creds)
        with allure.step("Проверка авторизации"):
            self.main_page.check_authorized()

    @allure.title("Авторизация через кнопку в форме регистрации")
    @pytest.mark.regression
    def test_auth_from_register_page(self, auth_creds: tuple[str, str]):
        """Авторизация через кнопку в форме регистрации"""
        with allure.step("Авторизация"):
            self.register_page.open()
            self.register_page.scroll_to_bottom()
            self.register_page.click_at_personal_account_button()
            self.login_page.login(*auth_creds)
        with allure.step("Проверка авторизации"):
            self.main_page.check_authorized()

    @allure.title("Авторизация через кнопку в форме восстановления пароля")
    @pytest.mark.regression
    def test_auth_from_restore_password_button(self, auth_creds: tuple[str, str]):
        """Авторизация через кнопку в форме восстановления пароля"""
        with allure.step("Авторизация"):
            self.login_page.open()
            self.login_page.click_restore_password_button()
            self.forgot_password_page.click_remembered_password()
            self.login_page.login(*auth_creds)
        with allure.step("Проверка авторизации"):
            self.main_page.check_authorized()


@allure.feature("Register")
class TestRegister(BaseTest):

    @allure.title("Успешная регистрация")
    @pytest.mark.smoke
    @pytest.mark.regression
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
    @pytest.mark.regression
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
    @pytest.mark.regression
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
    @pytest.mark.regression
    @pytest.mark.parametrize("password", ["12345", "abcde"])
    def test_registration_negative_by_password(self, password: str, register_data: tuple[str, str, str]):
        """Попытка регистрации с заполнением пароля менее 6 символов. Проверяется по всплывающей ошибке"""
        with allure.step("Регистрация"):
            name, email = register_data[0], register_data[1]
            self.register_page.open()
            self.register_page.register_user(name, email, password)
        with allure.step("Проверка, что регистрация не прошла"):
            self.register_page.assert_element_located(("xpath", '//p[text()="Некорректный пароль"]'))


@allure.feature("Navigation")
class TestNavigation(BaseTest):

    @allure.title("Проверка перехода в 'Личный кабинет'")
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_go_to_account(self, auth_creds: tuple[str, str]):
        """Проверка перехода в 'Личный кабинет'"""
        with allure.step("Авторизация"):
            self.login_page.open()
            self.login_page.login(*auth_creds)
        with allure.step("Переход в личный кабинет"):
            self.main_page.click_at_personal_account_button()
        with allure.step("Проверка, что открыт личный кабинет"):
            self.profile_page.check_profile_page_opened()

    @allure.title("Проверка перехода по клику на 'Конструктор'")
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_go_to_constructor(self):
        """Проверка перехода по клику на 'Конструктор'"""
        with allure.step("Переход по клику на конструктор"):
            self.login_page.open()
            self.login_page.click_at_constructor_area()
        with allure.step("Проверка перехода"):
            self.main_page.check_main_page_opened()

    @allure.title("Проверка перехода по клику на логотип 'Stellar Burgers'")
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_go_to_constructor_by_logo(self):
        """Проверка перехода по клику на логотип 'Stellar Burgers'"""
        with allure.step("Переход по клику на логотип"):
            self.login_page.open()
            self.login_page.click_at_stellar_logo()
        with allure.step("Проверка перехода"):
            self.main_page.check_main_page_opened()

    @allure.title("Проверка выхода через кнопку 'Выйти' в личном кабинете")
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_logout(self, auth_creds: tuple[str, str]):
        """Проверка выхода через кнопку "Выйти" в личном кабинете"""
        with allure.step("Авторизация"):
            self.login_page.open()
            self.login_page.login(*auth_creds)
        with allure.step("Переход в личный кабинет"):
            self.login_page.click_at_personal_account_button()
        with allure.step("Разлогин"):
            self.profile_page.logout()
        with allure.step("Проверка результата"):
            self.login_page.check_login_page_opened()

    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.parametrize("sector, another",
                             [
                                 ("sauces", "filling"),
                                 ("buns", "sauces"),
                                 ("filling", "sauces"),
                             ])
    def test_go_to_specific_sector(self, sector: str, another: str):
        """Проверка перехода к определённому разделу на главной странице.
        Клик сначала по другому сектору, т.к. 'buns' заранее предвыбран. Проверяется навигация
        """
        allure.dynamic.title(f"Проверка перехода к разделу {sector!r} на главной странице")
        with allure.step(f"Переход к разделу {sector!r}"):
            self.main_page.open()
            self.main_page.click_at_sector(another)
            self.main_page.click_at_sector(sector)
        with allure.step(f"Проверка, что раздел {sector!r} выбран"):
            self.main_page.check_sector_is_selected(sector)
