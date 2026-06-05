import pytest

from base.base_page import BasePage
from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from pages.register_page import RegisterPage


class BaseTest:
    @pytest.fixture(autouse=True)
    def setup_method(self, driver, env_config):
        self.base_page = BasePage(driver, env_config.timeout)
        self.login_page = LoginPage(driver, env_config.timeout)
        self.register_page = RegisterPage(driver, env_config.timeout)
        self.main_page = MainPage(driver, env_config.timeout)
        self.forgot_password_page = ForgotPasswordPage(driver, env_config.timeout)
        self.profile_page = ProfilePage(driver, env_config.timeout)
