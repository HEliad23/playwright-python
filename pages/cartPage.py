import allure
from playwright.sync_api import Page

from pages.basePage import BasePage
from pages.topBarPage import TopBarPage


class CartPage(TopBarPage):
    def __init__(self, page: Page):
        super().__init__(page)

    checkoutBtn = "//button[@id = 'checkout']"
    continueShoppingBtn = "//button[@id = 'continue-shopping']"
    title = "//span[@class = 'title']"

    def clickOnCheckOut(self):
        self.click(self.checkoutBtn)

    @allure.step("Check if you are in the cart page")
    def checkIfYoureInCartPage(self) -> bool:
        exp = "Your Cart"
        act = self.get_text(self.title)
        if exp == act:
            return True
        else:
            return False