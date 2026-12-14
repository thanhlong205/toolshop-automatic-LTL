import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
def test_login_valid_account_displays_account(auth_page, settings, account):
    """Mục tiêu: tái dùng đăng nhập. Tiền ĐK: storage_state. Mong đợi: truy cập được trang account."""
    profile = ProfilePage(auth_page, settings)
    profile.open("account")
    expect(auth_page.get_by_test_id("page-title")).to_contain_text("My account")
    expect(profile.menu).to_be_visible()
    expect(profile.menu).to_contain_text(account["first_name"])


def test_login_empty_form_shows_required_errors(page, settings):
    """Mục tiêu: validate trống. Tiền ĐK: chưa đăng nhập. Mong đợi: hiện lỗi email và mật khẩu."""
    login = LoginPage(page, settings)
    login.open("auth/login")
    login.submit.click()
    expect(login.email_error).to_contain_text("required")
    expect(login.password_error).to_contain_text("required")


def test_login_unknown_account_shows_error(page, settings):
    """Mục tiêu: đăng nhập sai. Tiền ĐK: email không tồn tại. Mong đợi: lỗi, không có phiên đăng nhập."""
    login = LoginPage(page, settings)
    login.login("ltl-nonexistent-account@example.com", "WrongRandom!7e84e6A")
    expect(login.login_error).to_be_visible()
    expect(login.menu).not_to_be_visible()


@pytest.mark.parametrize("field", ["first_name", "last_name", "city"])
def test_profile_registered_data_displays_correct_values(auth_page, settings, account, field):
    """Mục tiêu: dữ liệu hồ sơ. Tiền ĐK: tài khoản riêng. Mong đợi: hiển thị đúng giá trị đăng ký."""
    profile = ProfilePage(auth_page, settings)
    profile.open("account/profile")
    value = account["address"]["city"] if field == "city" else account[field]
    expect(getattr(profile, field)).to_have_value(value)


def test_contact_empty_form_shows_validation(page, settings):
    """Mục tiêu: bắt buộc nhập form. Tiền ĐK: khách chưa đăng nhập. Mong đợi: lỗi các trường trống."""
    contact = ContactPage(page, settings)
    contact.open("contact")
    contact.submit.click()
    expect(page.get_by_test_id("first-name-error")).to_contain_text("required")
    expect(page.get_by_test_id("message-error")).to_contain_text("required")


def test_contact_empty_attachment_sends_successfully(page, settings, account, empty_attachment):
    """Mục tiêu: upload. Tiền ĐK: file txt 0 byte và email riêng. Mong đợi: gửi liên hệ thành công."""
    contact = ContactPage(page, settings)
    contact.open("contact")
    contact.send(account["email"], empty_attachment)
    expect(contact.success).to_contain_text("Thanks for your message")
