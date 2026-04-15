from locators.login_locators import LoginPageLocators
from utils.self_healing import self_heal

class LoginPage:
    def __init__(self, page):
        self.page = page

    def enter_username(self, username):
        self_heal(self.page,LoginPageLocators.USERNAME_INPUT).fill(username)

    def enter_password(self, password):
        self_heal(self.page,LoginPageLocators.PASSWORD_INPUT).fill(password)

    def click_login(self):
        self_heal(self.page,LoginPageLocators.LOGIN_BUTTON).click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def is_login_successful(self):
        self.page.wait_for_url("**/dashboard/**", timeout=10000)
        return "/dashboard" in self.page.url