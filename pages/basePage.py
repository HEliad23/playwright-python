from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def click(self, locator) -> None:
        self.page.locator(locator).click()

    def clickOnElement(self, locator) -> None:
        locator.click()

    def getElementText(self, locator) -> str:
        return locator.inner_text()

    def fill_text(self, locator, txt: str) -> None:
        self.page.locator(locator).fill(txt)

    def get_text(self, locator) -> str:
        return self.page.locator(locator).inner_text()

    def fillText(self, locator, text) -> None:
        locator.fill(text)