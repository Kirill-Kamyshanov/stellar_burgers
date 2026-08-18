import allure
import pytest

from base.base_test import BaseTest


@pytest.mark.regression
@allure.feature("Auth")
class TestsAuth(BaseTest):
    @allure.title("Авторизация через кнопку 'Войти в аккаунт' на главной странице")
    @pytest.mark.smoke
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
    def test_auth_from_main_page_by_login_button(self, auth_creds: tuple[str, str]):
        """Авторизация через кнопку "Личный кабинет" на главной странице"""
        with allure.step("Авторизация"):
            self.main_page.open()
            self.main_page.click_at_personal_account_button()
            self.login_page.login(*auth_creds)
        with allure.step("Проверка авторизации"):
            self.main_page.check_authorized()

    @allure.title("Авторизация через кнопку в форме регистрации")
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
    def test_auth_from_restore_password_button(self, auth_creds: tuple[str, str]):
        """Авторизация через кнопку в форме восстановления пароля"""
        with allure.step("Авторизация"):
            self.login_page.open()
            self.login_page.click_restore_password_button()
            self.forgot_password_page.click_remembered_password()
            self.login_page.login(*auth_creds)
        with allure.step("Проверка авторизации"):
            self.main_page.check_authorized()
