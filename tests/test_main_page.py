from tests.base_test import BaseTest


class TestMainPage(BaseTest):

    def test_title(self):
        assert "Terminal X" in self.page.title()

    def test_logo_returns_to_main_page(self):
        self.cart_page.open()
        self.main_page.click_logo()
        self.main_page.wait_for_url("/women")
        assert self.page.url == "https://www.terminalx.com/women"

    def test_open_men(self):
        self.main_page.open_department("/men")
        self.main_page.wait_for_url("/men")
        assert self.main_page.is_department_visible("/men")

    def test_open_kids(self):
        self.main_page.open_department("/kids")
        self.main_page.wait_for_url("/kids")
        assert self.main_page.is_department_visible("/kids")

    def test_open_beauty(self):
        self.main_page.open_department("/beauty")
        self.main_page.wait_for_url("/beauty")
        assert self.main_page.is_department_visible("/beauty")

    def test_open_shipping_page(self):
        self.main_page.open_footer_link("/help-shipping")
        assert self.main_page.is_heading_visible("HELP-SHIPPING")

    def test_open_returns_page(self):
        self.main_page.open_footer_link("/help-returns")
        assert self.main_page.is_heading_visible("החזרות")

    def test_wrong_address(self):
        self.main_page.go_to("/no-such-page")
        assert self.main_page.is_not_found_visible()

        self.main_page.click_back_home()
        self.main_page.wait_for_url("/women")
        assert self.page.url == "https://www.terminalx.com/women"
