from tests.base_test import BaseTest


class TestMainPage(BaseTest):

    def test_title(self):
        assert "Terminal X" in self.page.title()

    def test_logo(self):
        assert self.main_page.is_logo_visible()

    def test_open_men(self):
        self.main_page.open_department("/men")
        assert "/men" in self.page.url

    def test_open_kids(self):
        self.main_page.open_department("/kids")
        assert "/kids" in self.page.url

    def test_open_brands(self):
        self.main_page.open_department("/brands")
        assert "/brands" in self.page.url

    def test_open_beauty(self):
        self.main_page.open_department("/beauty")
        assert "/beauty" in self.page.url

    def test_footer_links(self):
        assert self.main_page.is_footer_link_visible("/help-shipping")
        assert self.main_page.is_footer_link_visible("/help-returns")

    def test_wrong_address(self):
        self.main_page.go_to("/no-such-page")
        assert self.main_page.is_not_found_visible()
