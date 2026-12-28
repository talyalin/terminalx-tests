from pages.base_page import BasePage


class LoginPage(BasePage):

    __EMAIL_FIELD = "#qa-login-email-input"
    __PASSWORD_FIELD = "#qa-login-password-input"
    __LOGIN_BTN = "[data-test-id=qa-login-submit]"
    __ERROR = "[class*=tx-input-error]"
    __REGISTER_TAB = "[class*=tab-section] > div >> nth=1"
    __FIRST_NAME_FIELD = "#qa-register-firstname-input"

    def is_email_visible(self):
        return self.is_visible(self.__EMAIL_FIELD)

    def is_password_visible(self):
        return self.is_visible(self.__PASSWORD_FIELD)

    def click_login(self):
        self.click(self.__LOGIN_BTN)

    def get_num_errors(self):
        self.is_visible(self.__ERROR)
        return self.page.locator(self.__ERROR).count()

    def open_register_tab(self):
        self.click(self.__REGISTER_TAB)

    def is_first_name_visible(self):
        return self.is_visible(self.__FIRST_NAME_FIELD)
