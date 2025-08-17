import allure
import pytest

from pages.cartPage import CartPage
from pages.checkoutPage import CheckoutPage
from pages.completePage import CompletePage
from pages.loginPage import LoginPage
from pages.overviewPage import OverviewPage
from pages.productPage import ProductPage
from pages.productsPage import ProductsPage
from pages.topBarPage import TopBarPage

@pytest.fixture(scope="function", autouse=True)
def setup(request, browser):
    request.cls.page = browser.new_page()
    request.cls.page.goto("https://www.saucedemo.com")
    request.cls.loginPage = LoginPage(request.cls.page)
    request.cls.productPage = ProductPage(request.cls.page)
    request.cls.productsPage = ProductsPage(request.cls.page)
    request.cls.topBarPage = TopBarPage(request.cls.page)
    request.cls.cartPage = CartPage(request.cls.page)
    request.cls.checkoutPage = CheckoutPage(request.cls.page)
    request.cls.overviewPage = OverviewPage(request.cls.page)
    request.cls.completePage = CompletePage(request.cls.page)
    yield
    request.cls.page.close()