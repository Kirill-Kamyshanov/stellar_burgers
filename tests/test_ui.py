from time import sleep

import pytest

from base.base_test import BaseTest
from config.environments import test_users
from pages.main_page import MainPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestsAuth(BaseTest):

    def test_auth_from_main_page_by_enter_acc_button(self, auth_creds):
        """Авторизация через кнопку "Войти в аккаунт" на главной странице"""
        self.main_page.open()
        self.main_page.click_enter_acc_button()
        self.login_page.login(*auth_creds)
        # Проверка авторизации
        self.main_page.check_authorized()


    def test_auth_from_main_page_by_login_button(self, auth_creds):
        """Авторизация через кнопку "Личный кабинет" на главной странице"""
        self.main_page.open()
        self.main_page.go_to_login_page()
        self.login_page.login(*auth_creds)
        # Проверка авторизации
        self.main_page.check_authorized()


    def test_auth_from_register_page(self, auth_creds):
        """Авторизация через кнопку в форме регистрации"""
        self.register_page.open()
        self.register_page.scroll_to_bottom()
        self.register_page.go_to_login_page()
        self.login_page.login(*auth_creds)
        # Проверка авторизации
        self.main_page.check_authorized()



    def test_auth_from_restore_password_button(self, auth_creds):
        """Авторизация через кнопку в форме восстановления пароля"""
        self.login_page.open()
        self.login_page.click_restore_password_button()
        self.forgot_password_page.click_remembered_password()
        self.login_page.login(*auth_creds)
        # Проверка авторизации
        self.main_page.check_authorized()



class TestRegister(BaseTest):

    def test_registration_success(self, register_data):
        """Успешная регистрация"""
        self.register_page.open()
        # регистрация
        self.register_page.register_user(*register_data)
        # Проверка регистрации
        self.login_page.wait_url_changes("/login")
        self.login_page.login(*(register_data[1:]))
        self.main_page.check_authorized()


    def test_registration_negative_by_name(self, register_data):
        """Попытка регистрации с пустым значением поля 'Имя'.
        Ошибка не отображается, поэтому проверяется по текущей странице.
        На реальном проекте я бы поднял вопрос о добавлении всплывающей ошибки и временно навесил бы sleep(0.5)
        """
        self.register_page.open()
        # регистрация
        self.register_page.register_user("", *register_data[1:])
        # проверка не успеха
        self.register_page.check_register_page_opened()


    @pytest.mark.parametrize("email", ["domoded@mailru", "domodedya.ru", "@gmail.com", "domoded@.ru", ""])
    def test_registration_negative_by_email(self, register_data, email):
        """Попытка регистрации с невалидным форматом эл. почты
        Ошибка не отображается, поэтому проверяется по текущей странице
        На реальном проекте я бы поднял вопрос о добавлении всплывающей ошибки и временно навесил бы sleep(0.5)
        """
        name, password = register_data[0], register_data[-1]
        self.register_page.open()
        # регистрация
        self.register_page.register_user(name, email, password)
        # проверка не успеха
        self.register_page.check_register_page_opened()

    @pytest.mark.parametrize("password", ["12345", "abcde"])
    def test_registration_negative_by_password(self, password, register_data):
        """Попытка регистрации с заполнением пароля менее 6 символов. Проверяется по всплывающей ошибке"""
        name, email = register_data[0], register_data[1]
        self.register_page.open()
        # регистрация
        self.register_page.register_user(name, email, password)
        # проверка не успеха
        self.register_page.assert_element_located(("xpath", '//p[text()="Некорректный пароль"]'))




class TestNavigation(BaseTest):

    def test_go_to_account(self, auth_creds):
        """Проверка перехода в 'Личный кабинет'"""
        # авторизация
        self.login_page.open()
        self.login_page.login(*auth_creds)
        # переход в личный кабинет
        self.main_page.go_to_login_page()
        # проверка перехода в ЛК
        self.profile_page.check_profile_page_opened()


    def test_go_to_constructor(self):
        """Проверка перехода по клику на 'Конструктор'"""
        # переход по клику на конструктор
        self.login_page.open()
        self.login_page.click_at_constructor_area()
        # Проверка перехода
        self.main_page.check_main_page_opened()



    def test_go_to_constructor_by_logo(self):
        """Проверка перехода по клику на логотип 'Stellar Burgers'"""
        # Переход по клику на логотип
        self.login_page.open()
        self.login_page.click_at_stellar_logo()
        # Проверка перехода
        self.main_page.check_main_page_opened()



    def test_logout(self, auth_creds):
        """Проверка выхода через кнопку "Выйти" в личном кабинете"""
        # авторизация
        self.login_page.open()
        self.login_page.login(*auth_creds)
        # Переход в личный кабинет
        self.login_page.go_to_login_page()
        # Разлогин
        self.profile_page.logout()
        # Проверка результата
        self.login_page.check_login_page_opened()


    @pytest.mark.parametrize("sector, another",
                             [
                                 ("sauces", "filling"),
                                 ("buns", "sauces"),
                                 ("filling", "sauces"),
                             ])
    def test_go_to_specific_sector(self, sector, another):
        """Проверка перехода к определённому разделу на главной странице.
        Клик сначала по другому сектору, т.к. 'buns' заранее предвыбран. Проверяется навигация
        """
        self.main_page.open()
        self.main_page.click_at_sector(another)
        self.main_page.click_at_sector(sector)
        self.main_page.check_sector_is_selected(sector)