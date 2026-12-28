from pages.base_page import BasePage


class CategoryPage(BasePage):

    __PRODUCT = "li:has([data-test-id=qa-product-link])"
    __REGULAR_PRODUCT = __PRODUCT + ":not(:has([href*=stampa_sale], [class*=not-available]))"
    __NAME = "[class*=title_]"
    __PRICE = "[class*=final-price]"
    __SORT_LIST = "[name=sortField]"
    __TSHIRTS_LINK = "main [href='/women/tops/tshirts']"

    __LOW_TO_HIGH = 4
    __HIGH_TO_LOW = 5

    def open(self):
        self.go_to("/women/tops")

    def are_products_visible(self):
        return self.is_visible(self.__PRODUCT)

    def get_first_name(self):
        return self.get_text(f"{self.__PRODUCT} >> nth=0 >> {self.__NAME}")

    def get_prices(self):
        prices = []
        for i in range(5):
            prices.append(self.get_price(f"{self.__PRODUCT} >> nth={i} >> {self.__PRICE}"))
        return prices

    def sort_low_to_high(self):
        self.__sort(self.__LOW_TO_HIGH)

    def sort_high_to_low(self):
        self.__sort(self.__HIGH_TO_LOW)

    def __sort(self, option):
        self.page.locator(self.__SORT_LIST).select_option(index=option)
        self.wait_for_url("product_list_order=price")
        self.page.goto(self.page.url)

    def open_tshirts(self):
        self.click(self.__TSHIRTS_LINK)
        self.wait_for_url("/women/tops/tshirts")

    def open_regular_product(self):
        self.click(f"{self.__REGULAR_PRODUCT} >> nth=0 >> {self.__NAME}")
