from time import sleep

import pytest

from base.base_test import BaseTest
from config.environments import test_users
from pages.main_page import MainPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestsAuth(BaseTest):

    def test_auth_from_main_page_by_enter_acc_button(self, env_config, auth_creds):
        """Авторизация через кнопку "Войти в аккаунт" на главной странице"""
        self.main_page.open()
        self.main_page.click_enter_acc_button()
        self.login_page.login(*auth_creds)
        # Проверка авторизации
        self.main_page.check_authorized()


    def test_auth_from_main_page_by_login_button(self, env_config, auth_creds):
        """Авторизация через кнопку "Личный кабинет" на главной странице"""
        self.main_page.open()
        self.main_page.go_to_login_page()
        self.login_page.login(*auth_creds)
        # Проверка авторизации
        self.main_page.check_authorized()


    def test_auth_from_register_page(self, env_config, auth_creds):
        """Авторизация через кнопку в форме регистрации"""
        self.register_page.open()
        self.register_page.scroll_to_bottom()
        self.register_page.go_to_login_page()
        self.login_page.login(*auth_creds)
        # Проверка авторизации
        self.main_page.check_authorized()



    def test_auth_from_restore_password_button(self, env_config, auth_creds):
        """Авторизация через кнопку в форме восстановления пароля"""
        self.login_page.open()
        self.login_page.click_restore_password_button()
        self.forgot_password_page.click_remembered_password()
        self.login_page.login(*auth_creds)
        # Проверка авторизации
        self.main_page.check_authorized()



class TestRegister(BaseTest):

    def test_registration_success(self, env_config, register_data):
        """Успешная регистрация"""
        self.register_page.open()
        # регистрация
        self.register_page.register_user(*register_data)
        # Проверка регистрации
        self.login_page.wait_url_changes("/login")
        self.login_page.login(*(register_data[1:]))
        self.main_page.check_authorized()


    def test_registration_negative_by_name(self, env_config, register_data):
        """Попытка регистрации с пустым значением поля 'Имя'.
        Ошибка не отображается, поэтому проверяется по текущей странице.
        На реальном проекте я бы поднял вопрос о добавлении всплывающей ошибки и временно навесил бы sleep(0.5)
        """
        self.register_page.open()
        # регистрация
        self.register_page.register_user("", *register_data[1:])
        # проверка не успеха
        self.register_page.assert_element_located(("xpath", '//button[text()="Зарегистрироваться"]'))
        self.register_page.check_url("/register")


    @pytest.mark.parametrize("email", ["domoded@mailru", "domodedya.ru", "@gmail.com", "domoded@.ru", ""])
    def test_registration_negative_by_email(self, env_config, register_data, email):
        """Попытка регистрации с невалидным форматом эл. почты
        Ошибка не отображается, поэтому проверяется по текущей странице
        На реальном проекте я бы поднял вопрос о добавлении всплывающей ошибки и временно навесил бы sleep(0.5)
        """
        name, password = register_data[0], register_data[-1]
        self.register_page.open()
        # регистрация
        self.register_page.register_user(name, email, password)
        # проверка не успеха
        self.register_page.check_url("/register")

    @pytest.mark.parametrize("password", ["12345", "abcde"])
    def test_registration_negative_by_password(self, env_config, password, register_data):
        """Попытка регистрации с заполнением пароля менее 6 символов. Проверяется по всплывающей ошибке"""
        name, email = register_data[0], register_data[1]
        self.register_page.open()
        # регистрация
        self.register_page.register_user(name, email, password)
        # проверка не успеха
        self.register_page.assert_element_located(("xpath", '//p[text()="Некорректный пароль"]'))










# Навигация:
# Проверка перехода в "Личный кабинет"
# Проверка перехода по клику на "Конструктор"
# Проверка перехода по клику на логотип Stellar Burgers
# Проверка выхода через кнопку "Выйти" в личном кабинете

# Переходы по разделам:
# Проверка перехода к разделу "Булки"
# Проверка перехода к разделу "Соусы"
# Проверка перехода к разделу "Начинки"