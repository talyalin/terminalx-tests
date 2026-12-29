from tests.base_test import BaseTest


class TestLogin(BaseTest):

    def test_login_window_opens(self):
        self.main_page.open_login()
        assert self.login_page.is_email_visible()
        assert self.login_page.is_password_visible()

    def test_empty_login(self):
        self.main_page.open_login()
        self.login_page.click_login()
        assert self.login_page.get_errors() == ["שדה חובה", "שדה חובה"]

    def test_login_with_invalid_email(self):
        self.main_page.open_login()
        self.login_page.fill_login("not-an-email", "12345678")
        self.login_page.click_login()
        assert self.login_page.get_email_error() == "כתובת מייל לא תקינה"

    def test_empty_registration(self):
        self.main_page.open_login()
        self.login_page.open_register_tab()
        self.login_page.click_register()
        assert len(self.login_page.get_errors()) == 6
