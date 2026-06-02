from time import sleep

from utils.ui_helper import UIHelper


class BasePage(UIHelper):
    host = "https://stellarburgers.education-services.ru"
    endpoint = None

    # Общие локаторы в шапке сервиса
    _CONSTRUCTOR_BUTTON_LOC = ("xpath" , '//p[text()="Конструктор"]')
    _PERSONAL_ACCOUNT_BUTTON_LOC = ("xpath", '//p[text()="Личный Кабинет"]')
    _BURGER_LOGO_BUTTON_LOC = ("css selector", '[class="AppHeader_header__logo__2D0X2"]')



    def click_at_constructor_area(self):
        """Переход к конструктору через область в шапке сайта"""
        self.click(self._CONSTRUCTOR_BUTTON_LOC)


    def go_to_login_page(self):
        """Переход на страницу авторизации для анрега / страницу профиля для рега через кнопку 'Личный кабинет'"""
        self.click(self._PERSONAL_ACCOUNT_BUTTON_LOC)

    def click_at_stellar_logo(self):
        self.click(self._BURGER_LOGO_BUTTON_LOC)

