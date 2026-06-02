from time import sleep

from base.base_test import BaseTest
from config.environments import test_users
from pages.main_page import MainPage


class Tests(BaseTest):

    def test_auth_from_main_page_by_enter_acc_button(self, env_config, creds):
        """Авторизация через кнопку "Войти в аккаунт" на главной странице"""
        self.main_page.open()
        self.main_page.click_enter_acc_button()
        self.login_page.login(*creds)
        # Проверка авторизации
        self.main_page.check_authorized()


    def test_auth_from_main_page_by_login_button(self, env_config, creds):
        """Авторизация через кнопку "Личный кабинет" на главной странице"""
        self.main_page.open()
        self.main_page.go_to_login_page()
        self.login_page.login(*creds)
        # Проверка авторизации
        self.main_page.check_authorized()


    def test_auth_from_register_page(self, env_config, creds):
        """Авторизация через кнопку в форме регистрации"""
        self.register_page.open()
        self.register_page.scroll_to_bottom()
        self.register_page.go_to_login_page()
        self.login_page.login(*creds)
        # Проверка авторизации
        self.main_page.check_authorized()



    def test_auth_from_restore_password_button(self, env_config, creds):
        """Авторизация через кнопку в форме восстановления пароля"""
        self.login_page.open()
        self.login_page.click_restore_password_button()
        self.forgot_password_page.restore_password(creds[-1])
        sleep(1)
# Вход через кнопку в форме восстановления пароля (с логина)






# Регистрация:
# Позитивный тест на успешную регистрацию
# Негативный тест на поле "Имя" (пустое значение)
# Негативный тест на поле "Email" (невалидный формат)
# Негативный тест на поле "Пароль" (менее 6 символов)

# Навигация:
# Проверка перехода в "Личный кабинет"
# Проверка перехода по клику на "Конструктор"
# Проверка перехода по клику на логотип Stellar Burgers
# Проверка выхода через кнопку "Выйти" в личном кабинете

# Переходы по разделам:
# Проверка перехода к разделу "Булки"
# Проверка перехода к разделу "Соусы"
# Проверка перехода к разделу "Начинки"