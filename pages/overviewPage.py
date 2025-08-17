import allure
from playwright.sync_api import Page

from pages.basePage import BasePage


class OverviewPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    title = "//span[@class = 'title']"
    cancelBtn = "//*[@id = 'cancel']"
    finishBtn = "//*[@id = 'Finish']"

    @allure.step("Check if you're in overview page")
    def checkIfYoureInOverviewPage(self) -> bool:
        exp = "Checkout: Overview"
        act = self.get_text(self.title)
        if exp == act:
            return True
        else:
            return False

    @allure.step("Click on cancel")
    def clickOnCancel(self):
        self.click(self.cancelBtn)

    @allure.step("Click on finish")
    def clickOnFinish(self):
        self.click(self.finishBtn)
