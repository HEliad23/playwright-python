from tests.baseTest import BaseTest


class Test_Cart(BaseTest):

    def test_01_moveToCheckout_withoutProducts(self):
        self.loginPage.login("standard_user", "secret_sauce")
        self.productsPage.openCart()
        self.cartPage.clickOnCheckOut()
        assert self.cartPage.checkIfYoureInCartPage()

    def test_02_moveToCheckout_withOneProduct(self):
        self.loginPage.login("standard_user", "secret_sauce")
        self.productsPage.clickOnTheChosenProductBtn("Sauce Labs Backpack")
        self.productsPage.openCart()
        self.cartPage.clickOnCheckOut()
        assert self.checkoutPage.checkIfYoureInCheckoutPage()

    def test_03_moveToCheckout_withTwoProducts(self):
        self.loginPage.login("standard_user", "secret_sauce")
        self.productsPage.clickOnTheChosenProductBtn("Sauce Labs Backpack")
        self.productsPage.clickOnTheChosenProductBtn("Sauce Labs Bike Light")
        self.productsPage.openCart()
        self.cartPage.clickOnCheckOut()
        assert self.checkoutPage.checkIfYoureInCheckoutPage()