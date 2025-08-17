from itertools import count

import allure
from playwright.sync_api import Page
from pages.basePage import BasePage
from pages.topBarPage import TopBarPage


class ProductsPage(TopBarPage):

    def __init__(self, page: Page):
        super().__init__(page)
        self.productsList = self.page.locator("//div[@class='inventory_item_name ']")
        self.addToCartOrRemoveBtn = self.page.locator("//div[@class = 'pricebar']//button[contains(@class, 'btn_small')]")

    pageTitle = "//span[@class = 'title']"


    def chooseProduct(self, name: str) -> None:
        count = self.productsList.count()
        for i in range(count):
            title = self.productsList.nth(i).inner_text()
            if title == name:
                self.clickOnElement(self.productsList.nth(i))
                return
        print("there is not product with this name")

    @allure.step("click on the chosen button of {productName} product")
    def clickOnTheChosenProductBtn(self, productName):
        count = self.productsList.count()
        for i in range(count):
            title = self.productsList.nth(i).inner_text()
            if title == productName:
                self.clickOnElement(self.addToCartOrRemoveBtn.nth(i))
                return
        print("there is not product with this name")

    @allure.step("check if the product name is {productName}")
    def getTheProductBtnText(self, productName):
        count = self.productsList.count()
        for i in range(count):
            title = self.productsList.nth(i).inner_text()
            if title == productName:
                self.get_text(self.addToCartOrRemoveBtn.nth(i))
                return
        print("there is not product with this name")


    def getThePageTitle(self) -> str:
        thePageTitle: str = self.get_text(self.pageTitle)
        print(thePageTitle)
        return thePageTitle


