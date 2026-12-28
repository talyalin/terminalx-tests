from tests.base_test import BaseTest


class TestLogin(BaseTest):

    def test_login_window_opens(self):
        self.main_page.open_login()
        assert self.login_page.is_email_visible()
        assert self.login_page.is_password_visible()

    def test_empty_login(self):
        self.main_page.open_login()
        self.login_page.click_login()

        expected = 2
        actual = self.login_page.get_num_errors()
        assert expected == actual

    def test_register_tab(self):
        self.main_page.open_login()
        self.login_page.open_register_tab()
        assert self.login_page.is_first_name_visible()
