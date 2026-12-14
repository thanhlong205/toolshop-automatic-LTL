from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.titles = page.get_by_test_id("product-title")
        self.quantities = page.get_by_test_id("product-quantity")
        self.unit_prices = page.get_by_test_id("product-price")
        self.line_prices = page.get_by_test_id("line-price")
        self.total = page.get_by_test_id("cart-total")
        self.remove_buttons = page.locator("a.btn-danger, button.btn-danger")
        self.proceed = page.get_by_test_id("proceed-1")
        self.address_proceed = page.get_by_test_id("proceed-3")
        self.payment_method = page.get_by_test_id("payment-method")
        self.finish = page.get_by_test_id("finish")
        self.success = page.get_by_test_id("payment-success-message")

    def remove_first(self):
        self.remove_buttons.first.click()

    def proceed_to_payment(self):
        self.proceed.click()
        self.page.get_by_test_id("proceed-2").click()
        street = "address" if self.settings.address_style == "legacy" else "street"
        postcode = "postcode" if self.settings.address_style == "legacy" else "postal_code"
        for field, value in (
            (street, "12 Le Loi"),
            ("city", "Da Nang"),
            ("state", "Da Nang"),
            (postcode, "550000"),
        ):
            self.page.get_by_test_id(field).fill(value)
        country = self.page.get_by_test_id("country")
        if country.evaluate("el => el.tagName") == "SELECT":
            country.select_option("VN")
        else:
            country.fill("VN")
        # Các bản PROD mới bổ sung số nhà bắt buộc; BUGGY vẫn dùng form địa chỉ cũ.
        house_number = self.page.get_by_test_id("house_number")
        if house_number.count():
            house_number.fill("12")
        self.address_proceed.click()

    def pay_cash(self):
        self.payment_method.select_option("cash-on-delivery")
        self.finish.click()
