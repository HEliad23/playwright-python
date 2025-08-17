import allure
import pytest
from playwright.sync_api import expect

from tests.baseTest import BaseTest
from utils.excel_reader import get_test_data


class Test_checkout(BaseTest):

    @pytest.mark.parametrize("username,password, productName, lastName, zipCode", get_test_data("Checkout_test_01"))
    @allure.description("Check the error message after checkout product without fill first name")
    @allure.title("Checkout without fill first name")
    def test_01_checkoutWithoutFirstName(self, username, password, productName, lastName, zipCode):
        self.loginPage.login(username, password)
        self.productsPage.clickOnTheChosenProductBtn(productName)
        self.productsPage.openCart()
        self.cartPage.clickOnCheckOut()
        self.checkoutPage.fillLastName(lastName)
        self.checkoutPage.fillZip(str(zipCode))
        self.checkoutPage.clickOnContinue()
        expectedError = "Error: First Name is required"
        actualError = self.checkoutPage.getErrorMsgText()
        assert expectedError == actualError, f"The error msg is incorrect"

    @pytest.mark.parametrize("username,password, productName, firstName, zipCode", get_test_data("Checkout_test_02"))
    @allure.description("Check the error message after checkout product without fill last name")
    @allure.title("Checkout without fill last name")
    def test_02_checkoutWithoutLastName(self, username, password, productName, firstName, zipCode):
        self.loginPage.login(username, password)
        self.productsPage.clickOnTheChosenProductBtn(productName)
        self.productsPage.openCart()
        self.cartPage.clickOnCheckOut()
        self.checkoutPage.fillFirstName(firstName)
        self.checkoutPage.fillZip(str(zipCode))
        self.checkoutPage.clickOnContinue()
        expectedError = "Error: Last Name is required"
        actualError = self.checkoutPage.getErrorMsgText()
        assert expectedError == actualError, f"The error msg is incorrect"

    @pytest.mark.parametrize("username,password, productName, firstName, lastName", get_test_data("Checkout_test_03"))
    @allure.description("Check the error message after checkout product without fill zip")
    @allure.title("Checkout without fill zip")
    def test_03_checkoutWithoutZip(self, username, password, productName, firstName, lastName):
        self.loginPage.login(username, password)
        self.productsPage.clickOnTheChosenProductBtn(productName)
        self.productsPage.openCart()
        self.cartPage.clickOnCheckOut()
        self.checkoutPage.fillFirstName(firstName)
        self.checkoutPage.fillLastName(lastName)
        self.checkoutPage.clickOnContinue()
        expectedError = "Error: Postal Code is required"
        actualError = self.checkoutPage.getErrorMsgText()
        assert expectedError == actualError, f"The error msg is incorrect"

    @pytest.mark.parametrize("username,password, productName, firstName, lastName, zipCode", get_test_data("Checkout_test_04"))
    @allure.description("Check the error message after checkout product when fill invalid information values")
    @allure.title("Checkout with invalid values")
    def test_04_checkoutWithInvalidValues(self, username, password, productName, firstName, lastName, zipCode):
        self.loginPage.login(username, password)
        self.productsPage.clickOnTheChosenProductBtn(productName)
        self.productsPage.openCart()
        self.cartPage.clickOnCheckOut()
        self.checkoutPage.fillFirstName(firstName)
        self.checkoutPage.fillLastName(lastName)
        self.checkoutPage.fillZip(str(zipCode))
        self.checkoutPage.clickOnContinue()
        assert self.checkoutPage.checkIfYoureInCheckoutPage(), f"You're not in Checkout page"

    @allure.description("Check the error message after checkout product when fill valid information values")
    @allure.title("Checkout with valid values")
    def test_05_checkoutWithValidValues(self):
        self.loginPage.login("standard_user", "secret_sauce")
        self.productsPage.clickOnTheChosenProductBtn("Sauce Labs Backpack")
        self.productsPage.openCart()
        self.cartPage.clickOnCheckOut()
        self.checkoutPage.fillFirstName("fn")
        self.checkoutPage.fillLastName("ln")
        self.checkoutPage.fillZip("123")
        self.checkoutPage.clickOnContinue()
        assert self.overviewPage.checkIfYoureInOverviewPage(), f"You're not in Checkout page"

    @allure.description("Check the page name that display after clicking on cancel in overview page")
    @allure.title("Checkout with invalid values and cancel")
    def test_06_checkoutWithValidValuesAndCancel(self):
        self.loginPage.login("standard_user", "secret_sauce")
        self.productsPage.clickOnTheChosenProductBtn("Sauce Labs Backpack")
        self.productsPage.openCart()
        self.cartPage.clickOnCheckOut()
        self.checkoutPage.fillFirstName("fn")
        self.checkoutPage.fillLastName("ln")
        self.checkoutPage.fillZip("123")
        self.checkoutPage.clickOnContinue()
        self.overviewPage.clickOnCancel()
        assert self.overviewPage.checkIfYoureInOverviewPage(), f"You're not in Checkout page"

    @allure.description("Check the page name that display after clicking on finish in overview page")
    @allure.title("Checkout with invalid values and finish")
    def test_07_checkoutWithValidValuesAndFinish(self):
        self.loginPage.login("standard_user", "secret_sauce")
        self.productsPage.clickOnTheChosenProductBtn("Sauce Labs Backpack")
        self.productsPage.openCart()
        self.cartPage.clickOnCheckOut()
        self.checkoutPage.fillFirstName("fn")
        self.checkoutPage.fillLastName("ln")
        self.checkoutPage.fillZip("123")
        self.checkoutPage.clickOnContinue()
        self.overviewPage.clickOnFinish()
        assert self.completePage.checkIfYoureInCompletePage(), f"You're not in Complete page"

    @allure.description("Check the page name that display after clicking on finish in overview page when you are not chose product")
    @allure.title("Checkout without products")
    def test_08_checkoutWithoutProduct(self):
        self.loginPage.login("standard_user", "secret_sauce")
        self.productsPage.openCart()
        self.cartPage.clickOnCheckOut()
        self.checkoutPage.fillFirstName("fn")
        self.checkoutPage.fillLastName("ln")
        self.checkoutPage.fillZip("123")
        self.checkoutPage.clickOnContinue()
        self.overviewPage.clickOnFinish()
        assert self.overviewPage.checkIfYoureInOverviewPage(), f"You're not in overview page"

