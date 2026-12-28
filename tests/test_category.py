from tests.base_test import BaseTest


class TestCategory(BaseTest):

    def test_products_are_shown(self):
        self.category_page.open()
        assert self.category_page.are_products_visible()

    def test_product_has_name_and_price(self):
        self.category_page.open()
        assert self.category_page.get_first_name() != ""
        assert self.category_page.get_prices()[0] > 0

    def test_sort_low_to_high(self):
        self.category_page.open()
        self.category_page.sort_low_to_high()
        prices = self.category_page.get_prices()
        assert prices == sorted(prices)

    def test_sort_high_to_low(self):
        self.category_page.open()
        self.category_page.sort_high_to_low()
        prices = self.category_page.get_prices()
        assert prices == sorted(prices, reverse=True)

    def test_open_tshirts(self):
        self.category_page.open()
        self.category_page.open_tshirts()
        assert self.category_page.are_products_visible()
