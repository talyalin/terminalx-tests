from playwright.sync_api import Page, TimeoutError, expect


class BasePage:

    def __init__(self, page: Page):
        self.page = page

    def go_to(self, path):
        self.page.goto("https://www.terminalx.com" + path)

    def click(self, locator):
        self.page.locator(locator).click()

    def fill_text(self, locator, text):
        self.page.locator(locator).fill(text)

    def get_text(self, locator):
        return self.page.locator(locator).inner_text()

    def get_price(self, locator):
        number = ""
        for char in self.get_text(locator):
            if char.isdigit() or char == ".":
                number += char
        return float(number)

    def is_visible(self, locator):
        try:
            self.page.locator(locator).first.wait_for(timeout=15000)
            return True
        except TimeoutError:
            return False

    def wait_for_text(self, locator, text):
        expect(self.page.locator(locator)).to_contain_text(text, timeout=15000)

    def wait_for_url(self, text):
        self.page.wait_for_url(f"**{text}**")
