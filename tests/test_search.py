from tests.base_test import BaseTest


class TestSearch(BaseTest):

    def test_search_brand(self):
        self.main_page.search("nike")
        assert self.main_page.is_heading_visible("NIKE")

        for brand in self.category_page.get_brands():
            assert brand in ["NIKE", "JORDAN"]

    def test_search_product(self):
        self.main_page.search("שמלה")
        assert self.main_page.is_search_title_visible("שמלה")

        names = self.category_page.get_names()
        assert "שמל" in names[0]

    def test_search_unknown_word(self):
        self.main_page.search("zzzxqwv")
        assert self.main_page.is_search_title_visible("zzzxqwv")
