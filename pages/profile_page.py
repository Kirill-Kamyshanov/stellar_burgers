from base.base_page import BasePage
import allure

class ProfilePage(BasePage):

    _ACCOUNT_TEXT_LOC = ("xpath", '//p[text()="В этом разделе вы можете изменить свои персональные данные"]')
    _LOGOUT_BUTTON_LOC = ("xpath", '//button[text()="Выход"]')

    def check_profile_page_opened(self):
        """Проверка открытия страницы профиля авторизованного юзера"""
        assert self.find_element(self._ACCOUNT_TEXT_LOC).is_displayed(), \
            "Элемент с текстом для зарегистрированного юзера не отображён"


    def logout(self):
        """Разлогиниться"""
        self.click(self._LOGOUT_BUTTON_LOC)
