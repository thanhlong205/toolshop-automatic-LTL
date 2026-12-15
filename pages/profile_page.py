from pages.base_page import BasePage


class ProfilePage(BasePage):
    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.first_name = page.get_by_test_id("first-name")
        self.last_name = page.get_by_test_id("last-name")
        self.city = page.get_by_test_id("city")
        self.email = page.get_by_test_id("email")
