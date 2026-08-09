from dataclasses import dataclass
from enum import Enum


class Environment(Enum):
    DEV = "dev"
    STAGE = "stage"

    def __str__(self):
        return self.value


@dataclass
class UsersCreds:
    name: str
    email: str
    password: str


test_users = {
    "dev_user": UsersCreds(name="Varfolomey", email="varfolomeypeskov1604@mail.ru", password="iamacrayfish"),
    "stage_user": UsersCreds(name="Navuhodonosor", email="navuhodonosorpetrov1341@mail.ru", password="qwerty123")
}


@dataclass
class EnvironmentConfig:
    url: str
    timeout: int
    default_user: str

    def __str__(self):
        return f"- URL: {self.url}"


dev_base_url = "https://stellarburgers.education-services.ru/"
stage_base_url = "https://stellarburgers.education-services.ru/"
environments = {
    Environment.DEV: EnvironmentConfig(dev_base_url, 15, "dev_user"),
    Environment.STAGE: EnvironmentConfig(stage_base_url, 10, "stage_user")
}


def print_environment_info(env_name: str, browser: str, user_type=None):
    """Вывод информации о тестовом окружении"""
    try:
        env = Environment(env_name)
        config = environments[env]

        print("Environment:", env)
        print("URL:", config.url)
        print("Browser:", browser)

        user_type = user_type or config.default_user
        user = test_users.get(user_type)
        if user:
            print("User:", user.name)
        else:
            print(f"User type {user_type!r} not found")
    except ValueError:
        print(f"Environment {env_name!r} not found")
