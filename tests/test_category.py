from tests.base_test import BaseTest


class TestCategory(BaseTest):

    def test_every_product_has_name_and_price(self):
        self.category_page.open()
        names = self.category_page.get_names()
        prices = self.category_page.get_prices()

        assert len(names) > 0
        assert len(names) == len(prices)
        assert "" not in names
        assert min(prices) > 0

    def test_sort_low_to_high(self):
        self.category_page.open()
        self.category_page.sort_by("price_asc")
        prices = self.category_page.get_prices()

        assert len(prices) > 1
        assert prices == sorted(prices)

    def test_sort_high_to_low(self):
        self.category_page.open()
        self.category_page.sort_by("price_desc")
        prices = self.category_page.get_prices()

        assert len(prices) > 1
        assert prices == sorted(prices, reverse=True)

    def test_filter_by_brand(self):
        self.category_page.open()
        self.category_page.filter_by_brand("411")
        brands = self.category_page.get_brands()

        assert len(brands) > 0
        for brand in brands:
            assert brand == "AERIE"

    def test_open_tshirts(self):
        self.category_page.open()
        self.category_page.open_tshirts()
        assert self.category_page.is_heading_visible("shirt")
        assert len(self.category_page.get_names()) > 0
