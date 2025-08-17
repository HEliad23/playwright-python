import allure
from playwright.sync_api import Page

from pages.basePage import BasePage
from pages.topBarPage import TopBarPage


class ProductPage(TopBarPage):

    def __init__(self, page: Page):
        super().__init__(page)

    addToCartBtn = "//*[@id='add-to-cart']"
    backToProductsPageBtn = "//*[@id='back-to-products']"
    productName = "//div[contains(@class, 'inventory_details_name')]"


    @allure.step("Add to cart")
    def addToCart(self):
        self.click(self.addToCartBtn)

    @allure.step("Turn back to the product page")
    def backToProductsPage(self):
        self.click(self.backToProductsPageBtn)

    def getProductName(self) -> str:
        productName = self.get_text(self.productName)
        return productName

    @allure.step("Check if the name of product is {productName}")
    def isProductNameEqualsTo(self, productName) -> bool:
        expected = productName
        actual = self.productName
        if expected == actual:
            return True
        else:
            return False



























