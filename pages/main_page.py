import allure

from base.base_page import BasePage


class MainPage(BasePage):
    def __init__(self, driver, timeout: int):
        super().__init__(driver, timeout)
        self.sectors = {
            "filling": self._FILLING_SECTOR_LOC,
            "buns": self._BUNS_SECTOR_LOC,
            "sauces": self._SAUCES_SECTOR_LOC,
        }

    endpoint = None

    _LOGIN_BUTTON_LOC = ("xpath", '//button[text()="Войти в аккаунт"]')
    _CREATE_A_BURGER_TEXT_LOC = ("xpath", '//h1[text()="Соберите бургер"]')

    # Локаторы конструктора
    _FILLING_SECTOR_LOC = ("xpath", '//span[text()="Начинки"]/..')
    _BUNS_SECTOR_LOC = ("xpath", '//span[text()="Булки"]/..')
    _SAUCES_SECTOR_LOC = ("xpath", '//span[text()="Соусы"]/..')

    _FILLING_SECTOR_SIDE_TITLE_LOC = ("xpath", '//h2[text()="Начинки"]')
    _BUNS_SECTOR_SIDE_TITLE_LOC = ("xpath", '//h2[text()="Булки"]')
    _SAUCES_SECTOR_SIDE_TITLE_LOC = ("xpath", '//h2[text()="Соусы"]')

    # sectors = {"filling": _FILLING_SECTOR_LOC,
    #            "buns": _BUNS_SECTOR_LOC,
    #            "sauces": _SAUCES_SECTOR_LOC
    #            }

    @allure.step("Переход на страницу авторизации для анрега через кнопку 'Войти в аккаунт'")
    def click_enter_acc_button(self):
        """Переход на страницу авторизации для анрега через кнопку 'Войти в аккаунт'"""
        self.click(self._LOGIN_BUTTON_LOC)

    @allure.step("Проверка успешной авторизации")
    def check_authorized(self):
        """Проверка успешной авторизации"""
        self.click_at_personal_account_button()
        self.wait_visibility(("xpath", '//a[text()="Профиль"]'))
        self.check_url("/account/profile")

    @allure.step("Проверка открытия главной страницы")
    def check_main_page_opened(self):
        """Проверка открытия главной страницы"""
        assert self.find_element(self._CREATE_A_BURGER_TEXT_LOC).is_displayed(), "Главная страница не открыта"

    @allure.step("Клик на определённый сектор")
    def click_at_sector(self, sector: str):
        """Клик на определённый сектор. Доступны: sauces/buns/filling"""
        if sector.lower() not in self.sectors:
            raise ValueError("Выбран несуществующий сектор. Доступные: sauces/buns/filling")

        target_sector = self.sectors[sector.lower()]
        self.click(target_sector)
        self.wait.until(lambda d: "tab_tab_type_current" in self.find_element(target_sector).get_attribute("class"))

    @allure.step("Проверка, что нужный сектор выбран")
    def check_sector_is_selected(self, sector: str):
        """Проверка, что нужный сектор выбран"""
        if sector.lower() not in self.sectors:
            raise ValueError("Выбран несуществующий сектор. Доступные: sauces/buns/filling")

        target_sector = self.sectors[sector.lower()]
        classes = self.find_element(target_sector).get_attribute("class")
        assert "tab_tab_type_current" in classes, f"Область {sector!r} не выбрана"
