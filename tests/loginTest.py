import time

import pytest

from tests.baseTest import BaseTest
from utils.excel_reader import get_test_data


class Test1(BaseTest):

    @pytest.mark.parametrize("username,password", get_test_data("Login_test_01"))
    def test_01_sucsessfulyLogin(self, username, password):
        self.loginPage.login(username, password)
        act = self.productsPage.getThePageTitle()
        exp = "Products"
        time.sleep(9999)
        assert act == exp, f"You are not in product page"

    @pytest.mark.parametrize("username,password", get_test_data("Login_test_02"))
    def test_02_failedLogin(self, username, password):
        self.loginPage.login(username, password)
        act = self.loginPage.getErrorMsg()
        exp = "Epic sadface: Username and password do not match any user in this service"
        assert act == exp, f"Invalid error message"

    def test_03_noUsernameLogin(self):
        self.loginPage.login("", "secret_sauce")
        act = self.loginPage.getErrorMsg()
        exp = "Epic sadface: Username is required"
        assert act == exp, f"Invalid error message"

    def test_04_noPasswordLogin(self):
        self.loginPage.login("standard_usew", "")
        act = self.loginPage.getErrorMsg()
        exp = "Epic sadface: Password is required"
        assert act == exp, f"Invalid error message"

    def test_05_noUsernameAndPasswordLogin(self):
        self.loginPage.login("", "")
        act = self.loginPage.getErrorMsg()
        exp = "Epic sadface: Username is required"
        assert act == exp, f"Invalid error message"