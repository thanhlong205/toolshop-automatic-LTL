"""Thao tác dùng chung. Assertion thuộc về test, không đặt trong Page Object."""

from playwright.sync_api import Page

from config import Settings


class BasePage:
    def __init__(self, page: Page, settings: Settings):
        self.page = page
        self.settings = settings
        self.menu = page.get_by_test_id("nav-menu").or_(page.get_by_test_id("nav-user-menu"))
        self.cart_badge = page.get_by_test_id("cart-quantity")
        self.home_link = page.get_by_test_id("nav-home")
        # Footer cũ chưa có data-test; href là thuộc tính nghiệp vụ ổn định.
        self.github_link = page.locator('footer a[href*="github.com"]').first

    def open(self, path=""):
        self.page.goto(self.settings.web(path), wait_until="domcontentloaded")

    def open_github(self):
        with self.page.expect_popup() as popup:
            self.github_link.click()
        return popup.value
