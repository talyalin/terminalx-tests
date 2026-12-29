from playwright.sync_api import Page, TimeoutError


class BasePage:

    def __init__(self, page: Page):
        self.page = page

    def go_to(self, path):
        self.page.goto(path)

    def highlight(self, locator):
        self.page.locator(locator).first.highlight()

    def click(self, locator):
        self.highlight(locator)
        self.page.locator(locator).first.click()

    def fill_text(self, locator, text):
        self.highlight(locator)
        self.page.locator(locator).fill(text)

    def get_text(self, locator):
        return self.page.locator(locator).first.inner_text()

    def get_all_texts(self, locator):
        self.is_visible(locator)
        return self.page.locator(locator).all_inner_texts()

    def is_visible(self, locator):
        try:
            self.page.locator(locator).first.wait_for(timeout=15000)
            return True
        except TimeoutError:
            return False

    def is_text_visible(self, locator, text):
        return self.is_visible(f"{locator}:has-text('{text}')")

    def is_heading_visible(self, text):
        return self.is_text_visible("h1", text)

    def wait_for_url(self, text):
        self.page.wait_for_url(f"**{text}**")

    def to_number(self, price):
        return float(price.replace("₪", "").replace(",", ""))
