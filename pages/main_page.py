from pages.base_page import BasePage


class MainPage(BasePage):

    __LOGO = "[class*=header-logo_]"
    __LOGIN_BTN = "[data-test-id=qa-header-login-button]"
    __SEARCH_ICON = "[data-test-id=qa-header-search-button]"
    __SEARCH_FIELD = "[data-test-id=qa-search-box-input]"
    __SEARCH_TITLE = "[data-test-id=qa-search-results-page-title]"
    __NOT_FOUND = "[class*=error_code]"

    def open(self):
        self.go_to("/women")

    def is_logo_visible(self):
        return self.is_visible(self.__LOGO)

    def open_department(self, path):
        self.click(f"nav li [href='{path}']")
        self.wait_for_url(path)

    def is_footer_link_visible(self, path):
        return self.is_visible(f"#footer [href='{path}']")

    def open_login(self):
        self.click(self.__LOGIN_BTN)

    def open_search(self):
        self.click(self.__SEARCH_ICON)

    def is_search_field_visible(self):
        return self.is_visible(self.__SEARCH_FIELD)

    def search(self, text):
        self.open_search()
        self.fill_text(self.__SEARCH_FIELD, text)
        self.page.keyboard.press("Enter")
        self.wait_for_url(text)

    def is_search_title_visible(self):
        return self.is_visible(self.__SEARCH_TITLE)

    def is_not_found_visible(self):
        return self.is_visible(self.__NOT_FOUND)
