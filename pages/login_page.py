from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.email = page.get_by_test_id("email")
        # Một số bản Toolshop chưa có data-test trên input mật khẩu.
        self.password = page.locator('input[type="password"]').first
        self.submit = page.get_by_test_id("login-submit")
        self.email_error = page.get_by_test_id("email-error")
        self.password_error = page.get_by_test_id("password-error")
        self.login_error = page.get_by_test_id("login-error")

    def login(self, email, password):
        self.open("auth/login")
        self.email.fill(email)
        self.password.fill(password)
        self.submit.click()
