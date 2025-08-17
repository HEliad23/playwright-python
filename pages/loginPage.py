import allure
from playwright.sync_api import Page

from pages.basePage import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.userNameField = self.page.locator("//input[@id='user-name']")

    # userNameField = "//input[@id='user-name']"
    passwordField = "//input[@id='password']"
    loginBtn = "//input[@id='login-button']"
    errorMsg = "//h3[@data-test='error']"

    allure.step("login with username: {username} and password: {password}")
    def login(self, username, password):
        self.fillText(self.userNameField, username)
        # self.fill_text(self.userNameField, username)
        self.fill_text(self.passwordField, password)
        self.click(self.loginBtn)

    def getErrorMsg(self) -> str:
        errorMsg = self.get_text(self.errorMsg)
        return errorMsg

