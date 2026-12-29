from pages.base_page import BasePage


class LoginPage(BasePage):

    __EMAIL_FIELD = "#qa-login-email-input"
    __PASSWORD_FIELD = "#qa-login-password-input"
    __LOGIN_BTN = "[data-test-id=qa-login-submit]"
    __EMAIL_ERROR = "[data-test-id=qa-login-email-error]"
    __ERROR = "[class*=tx-input-error]"
    __REGISTER_TAB = "[class*=tab-section] > div >> nth=1"
    __REGISTER_BTN = "[class*=register-form] [type=submit]"

    def is_email_visible(self):
        return self.is_visible(self.__EMAIL_FIELD)

    def is_password_visible(self):
        return self.is_visible(self.__PASSWORD_FIELD)

    def fill_login(self, email, password):
        self.fill_text(self.__EMAIL_FIELD, email)
        self.fill_text(self.__PASSWORD_FIELD, password)

    def click_login(self):
        self.click(self.__LOGIN_BTN)

    def open_register_tab(self):
        self.click(self.__REGISTER_TAB)

    def click_register(self):
        self.click(self.__REGISTER_BTN)

    def get_email_error(self):
        return self.get_text(self.__EMAIL_ERROR)

    def get_errors(self):
        return self.get_all_texts(self.__ERROR)
