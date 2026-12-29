from pages.base_page import BasePage


class MainPage(BasePage):

    __LOGO = "[class*=header-logo_]"
    __LOGIN_BTN = "[data-test-id=qa-header-login-button]"
    __SEARCH_ICON = "[data-test-id=qa-header-search-button]"
    __SEARCH_FIELD = "[data-test-id=qa-search-box-input]"
    __SEARCH_TITLE = "[data-test-id=qa-search-results-page-title]"
    __NOT_FOUND = "[class*=error_code]"
    __BACK_HOME_BTN = "[class*=not-found_] a"

    def click_logo(self):
        self.click(self.__LOGO)

    def open_department(self, path):
        self.click(f"nav li [href='{path}']")

    def is_department_visible(self, path):
        return self.is_visible(f"main a[href*='{path}/']")

    def open_footer_link(self, path):
        self.click(f"#footer [href='{path}']")

    def open_login(self):
        self.click(self.__LOGIN_BTN)

    def search(self, text):
        self.click(self.__SEARCH_ICON)
        self.fill_text(self.__SEARCH_FIELD, text)
        self.page.keyboard.press("Enter")

    def is_search_title_visible(self, text):
        return self.is_text_visible(self.__SEARCH_TITLE, text)

    def is_not_found_visible(self):
        return self.is_visible(self.__NOT_FOUND)

    def click_back_home(self):
        self.click(self.__BACK_HOME_BTN)
