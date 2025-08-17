import allure
from playwright.sync_api import Page

from pages.basePage import BasePage


class CompletePage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    title = "//span[@class = 'title']"

    @allure.step("check if you're in the complete page")
    def checkIfYoureInCompletePage(self) -> bool:
        exp = "Checkout: Complete!"
        act = self.get_text(self.title)
        if exp == act:
            return True
        else:
            return False