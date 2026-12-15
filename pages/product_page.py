from pages.base_page import BasePage


class ProductPage(BasePage):
    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.name = page.get_by_test_id("product-name").first
        self.price = page.get_by_test_id("unit-price")
        self.description = page.get_by_test_id("product-description")
        self.quantity = page.get_by_test_id("quantity")
        self.increase = page.get_by_test_id("increase-quantity")
        self.decrease = page.get_by_test_id("decrease-quantity")
        self.add_button = page.get_by_test_id("add-to-cart")

    def add_to_cart(self, quantity=1):
        self.quantity.fill(str(quantity))
        self.add_button.click()

    def open_cart(self):
        self.page.get_by_test_id("nav-cart").click()
