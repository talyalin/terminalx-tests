from tests.base_test import BaseTest


class TestProduct(BaseTest):

    def test_product_details(self):
        self.category_page.open()
        self.category_page.open_regular_product()

        assert self.product_page.is_add_button_visible()
        assert self.product_page.get_name() != ""
        assert self.product_page.get_product_price() > 0

    def test_size_is_required(self):
        self.category_page.open()
        self.category_page.open_regular_product()

        self.product_page.click_add_to_cart()

        assert self.product_page.is_size_error_visible()
