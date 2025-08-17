import time

from tests.baseTest import BaseTest


class Test_AddToCartTest(BaseTest):

    def test_01_chooseProduct(self):
        self.loginPage.login("standard_user", "secret_sauce")
        self.productsPage.chooseProduct("Sauce Labs Bike Light")
        self.productPage.isProductNameEqualsTo("Sauce Labs Bike Light")

    def test_02_addToCartTheChosenProduct(self):
        self.loginPage.login("standard_user", "secret_sauce")
        self.productsPage.chooseProduct("Sauce Labs Bike Light")
        self.productPage.addToCart()
        assert self.topBarPage.isNumberInCartEqualTo(1)

    def test_03_addToCartFromProductsPage(self):
        self.loginPage.login("standard_user", "secret_sauce")
        self.productsPage.clickOnTheChosenProductBtn("Sauce Labs Bike Light")
        assert self.topBarPage.isNumberInCartEqualTo(1)

    def test_04_compareTheamountOfTheProductsInCart(self):
        self.loginPage.login("standard_user", "secret_sauce")
        self.productsPage.clickOnTheChosenProductBtn("Sauce Labs Bike Light")
        assert self.topBarPage.isNumberInCartEqualTo(1)


        # self.productPage.backToProductsPage()
        # self.productsPage.chooseProduct("Test.allTheThings() T-Shirt (Red)")
        # self.productPage.addToCart()
        # self.productPage.backToProductsPage()
        # self.productPage.openCart()