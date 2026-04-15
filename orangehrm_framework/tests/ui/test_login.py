import pytest
from orangehrm_framework.locators.login_locators import LoginPageLocators
from orangehrm_framework.pages.login_page import LoginPage
from orangehrm_framework.utils import config

@pytest.mark.ui
def test_valid_login(browser_context):
    page = browser_context.new_page()
    page.goto(config.BASE_URL, timeout=60000)


    login_page = LoginPage(page)
    login_page.login(config.ORANGE_USERNAME, config.ORANGE_PASSWORD)
    
    assert login_page.is_login_successful()
