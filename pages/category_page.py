from pages.base_page import BasePage


class CategoryPage(BasePage):

    __PRODUCT = "li[class*=listing-product]"
    __NAME = f"{__PRODUCT} a[class*=title_]"
    __BRAND = f"{__PRODUCT} [class*=right_] > span"
    __PRICE = f"{__PRODUCT} [class*=' final-price']"
    __REGULAR_PRODUCT = f"{__PRODUCT}:not(:has([href*=stampa_sale], [class*=not-available])) a[class*=title_]"
    __SORT_LIST = "[name=sortField]"
    __BRAND_FILTER = "h4 >> nth=5"
    __TSHIRTS_LINK = "main [href='/women/tops/tshirts']"

    def open(self):
        self.go_to("/women/tops")

    def get_names(self):
        return self.get_all_texts(self.__NAME)

    def get_brands(self):
        return self.get_all_texts(self.__BRAND)

    def get_prices(self):
        prices = []
        for price in self.get_all_texts(self.__PRICE):
            prices.append(self.to_number(price))
        return prices

    def sort_by(self, option):
        self.highlight(self.__SORT_LIST)
        self.page.locator(self.__SORT_LIST).select_option(option)
        self.wait_for_url(option)
        self.page.reload()

    def filter_by_brand(self, brand_id):
        self.click(self.__BRAND_FILTER)
        self.click(f"main [href='/women/tops?brand={brand_id}']")
        self.wait_for_url(brand_id)
        self.page.reload()

    def open_tshirts(self):
        self.click(self.__TSHIRTS_LINK)

    def open_product(self, number):
        self.click(f"{self.__NAME} >> nth={number}")

    def open_regular_product(self, number):
        self.click(f"{self.__REGULAR_PRODUCT} >> nth={number}")
