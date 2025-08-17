from unittest import addModuleCleanup

import allure
from playwright.sync_api import Page

from pages.basePage import BasePage


class TopBarPage(BasePage):

    cartBtn = "//*[@class='shopping_cart_link']"
    menuBtn = "//*[@id='react-burger-menu-btn']"
    amountNumberInCartLogo = "//*[@class = 'shopping_cart_badge']"

    def __init__(self, page: Page):
        super().__init__(page)

    @allure.step("Open cart")
    def openCart(self):
        self.click(self.cartBtn)

    @allure.step("Open menu")
    def openMenu(self):
        self.click(self.menuBtn)

    def getAmountInCart(self) ->int:
        amount = self.get_text(self.amountNumberInCartLogo)
        return int(amount)

    @allure.step("Check if the number of products in cart is {numberOfProducts}")
    def isNumberInCartEqualTo(self, numberOfProducts) ->bool:
        actual = numberOfProducts
        expected = self.getAmountInCart()
        print(expected)
        if actual == expected:
            return True
        else:
            return False