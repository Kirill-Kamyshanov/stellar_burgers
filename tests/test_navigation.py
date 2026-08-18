import allure
import pytest

from base.base_test import BaseTest


@pytest.mark.regression
@allure.feature("Navigation")
class TestNavigation(BaseTest):
    @allure.title("Проверка перехода в 'Личный кабинет'")
    @pytest.mark.smoke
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
    def test_go_to_constructor(self):
        """Проверка перехода по клику на 'Конструктор'"""
        with allure.step("Переход по клику на конструктор"):
            self.login_page.open()
            self.login_page.click_at_constructor_area()
        with allure.step("Проверка перехода"):
            self.main_page.check_main_page_opened()

    @allure.title("Проверка перехода по клику на логотип 'Stellar Burgers'")
    @pytest.mark.smoke
    def test_go_to_constructor_by_logo(self):
        """Проверка перехода по клику на логотип 'Stellar Burgers'"""
        with allure.step("Переход по клику на логотип"):
            self.login_page.open()
            self.login_page.click_at_stellar_logo()
        with allure.step("Проверка перехода"):
            self.main_page.check_main_page_opened()

    @allure.title("Проверка выхода через кнопку 'Выйти' в личном кабинете")
    @pytest.mark.smoke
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
    @pytest.mark.parametrize(
        "sector, another",
        [
            ("sauces", "filling"),
            ("buns", "sauces"),
            ("filling", "sauces"),
        ],
    )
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
