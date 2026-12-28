from tests.base_test import BaseTest


class TestSearch(BaseTest):

    def test_search_field_opens(self):
        self.main_page.open_search()
        assert self.main_page.is_search_field_visible()

    def test_search_brand(self):
        self.main_page.search("nike")
        assert self.category_page.are_products_visible()

    def test_search_unknown_word(self):
        self.main_page.search("zzzxqwv")
        assert self.main_page.is_search_title_visible()
