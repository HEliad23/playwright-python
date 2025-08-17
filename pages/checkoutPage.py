import allure
from playwright.sync_api import Page

from pages.topBarPage import TopBarPage


class CheckoutPage(TopBarPage):

    def __init__(self, page: Page):
        super().__init__(page)

    title = "//span[@class = 'title']"
    firstNameFld = "//input[@id='first-name']"
    lastNameFld = "//input[@id='last-name']"
    zipFld = "//input[@id='postal-code']"
    errorMsg = "//*[@data-test='error']"
    continueBtn = "//input[@id='continue']"

    @allure.step("Check if you're in checkout page")
    def checkIfYoureInCheckoutPage(self) -> bool:
        exp = "Checkout: Your Information"
        act = self.get_text(self.title)
        if exp == act:
            return True
        else:
            return False

    def getErrorMsgText(self) -> str:
        errorMsgText = self.get_text(self.errorMsg)
        return errorMsgText

    @allure.step("Fill the first name")
    def fillFirstName(self, firstName):
        self.fill_text(self.firstNameFld, firstName)

    @allure.step("Fill the last name")
    def fillLastName(self, lastName):
        self.fill_text(self.lastNameFld, lastName)

    @allure.step("Fill the zip field")
    def fillZip(self, zip):
        self.fill_text(self.zipFld, zip)

    @allure.step("Click on continue")
    def clickOnContinue(self):
        self.click(self.continueBtn)