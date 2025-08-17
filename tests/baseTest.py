from pages.cartPage import CartPage
from pages.checkoutPage import CheckoutPage
from pages.completePage import CompletePage
from pages.loginPage import LoginPage
from pages.overviewPage import OverviewPage
from pages.productPage import ProductPage
from pages.productsPage import ProductsPage
from pages.topBarPage import TopBarPage


class BaseTest:
    loginPage: LoginPage
    productsPage: ProductsPage
    productPage: ProductPage
    topBarPage: TopBarPage
    cartPage: CartPage
    checkoutPage: CheckoutPage
    overviewPage: OverviewPage
    completePage :CompletePage