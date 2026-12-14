from pages.base_page import BasePage


class ContactPage(BasePage):
    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.first_name = page.get_by_test_id("first-name")
        self.last_name = page.get_by_test_id("last-name")
        self.email = page.get_by_test_id("email")
        self.subject = page.get_by_test_id("subject")
        self.message = page.get_by_test_id("message")
        self.attachment = page.get_by_test_id("attachment")
        self.submit = page.get_by_test_id("contact-submit")
        self.success = page.locator(".alert-success")

    def send(self, email, attachment):
        self.first_name.fill("Thanh")
        self.last_name.fill("Long")
        self.email.fill(email)
        self.subject.select_option("customer-service")
        self.message.fill("Kiem thu tu dong: can ho tro thong tin san pham trong cua hang.")
        self.attachment.set_input_files(str(attachment))
        self.submit.click()
