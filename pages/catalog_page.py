from decimal import Decimal

from pages.base_page import BasePage


class CatalogPage(BasePage):
    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.names = page.get_by_test_id("product-name")
        self.prices = page.get_by_test_id("product-price")
        self.cards = page.locator('a[data-test^="product-"]')
        self.search_input = page.get_by_test_id("search-query")
        self.search_button = page.get_by_test_id("search-submit")
        self.reset_button = page.get_by_test_id("search-reset")
        self.sort_select = page.get_by_test_id("sort")
        self.no_results = page.get_by_test_id("no-results")
        self.results_container = page.locator(".col-md-9 .container")
        self.search_term = page.get_by_test_id("search-term")
        self.search_results = page.get_by_test_id("search_completed")
        self.sorted_results = page.get_by_test_id("sorting_completed")
        self.filtered_results = page.get_by_test_id("filter_completed")
        self.max_slider = page.locator(".ngx-slider-pointer-max")
        self.slider_track = page.locator(".ngx-slider-full-bar")

    def _products_response(self, response):
        return response.url.startswith(self.settings.api("products")) and response.request.method in (
            "GET",
            "QUERY",
        )

    def search(self, query):
        self.names.first.wait_for(state="visible")
        self.search_input.fill(query)
        with self.page.expect_response(self._products_response):
            self.search_button.click()
        self.search_results.wait_for(state="attached")

    def sort(self, value):
        with self.page.expect_response(self._products_response):
            self.sort_select.select_option(value)
        self.sorted_results.wait_for()

    def filter_category(self, label):
        with self.page.expect_response(self._products_response):
            self.page.get_by_label(label, exact=True).check()
        self.filtered_results.wait_for()

    def set_max_price(self, value):
        self.max_slider.scroll_into_view_if_needed()
        handle = self.max_slider.bounding_box()
        track = self.slider_track.bounding_box()
        minimum = float(self.max_slider.get_attribute("aria-valuemin"))
        maximum = float(self.max_slider.get_attribute("aria-valuemax"))
        target = (
            track["x"]
            + handle["width"] / 2
            + (track["width"] - handle["width"]) * (value - minimum) / (maximum - minimum)
        )
        # Kéo bằng chuột thật; chỉ một lần nhả chuột phát request lọc.
        self.page.mouse.move(handle["x"] + handle["width"] / 2, handle["y"] + handle["height"] / 2)
        self.page.mouse.down()
        self.page.mouse.move(target, handle["y"] + handle["height"] / 2, steps=10)
        with self.page.expect_response(self._products_response):
            self.page.mouse.up()

    def open_product(self, name):
        self.cards.filter(has=self.page.get_by_test_id("product-name").filter(has_text=name)).first.click()

    def price_values(self):
        return [
            Decimal(text.strip().replace("$", "").replace(",", ""))
            for text in self.prices.all_text_contents()
        ]
