"""Fixture session/function; tài khoản riêng; tái sử dụng đăng nhập, context độc lập."""

import json
import os
import secrets
from pathlib import Path

import pytest
from playwright.sync_api import expect

from config import Settings
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def settings():
    return Settings.from_env()


@pytest.fixture(scope="session", autouse=True)
def configure_playwright(playwright):
    playwright.selectors.set_test_id_attribute("data-test")
    expect.set_options(timeout=int(os.getenv("EXPECT_TIMEOUT", "10000")))


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "locale": "en-US", "viewport": {"width": 1440, "height": 1000}}


@pytest.fixture(scope="session")
def api(playwright, settings):
    context = playwright.request.new_context(extra_http_headers={"Accept": "application/json"}, timeout=30000)
    yield context
    context.dispose()


@pytest.fixture(scope="session")
def account_factory(api, settings):
    def create():
        account = {
            "first_name": "Thanh",
            "last_name": "Long",
            "dob": "2003-05-20",
            "phone": "0901234567",
            "email": f"ltl-{secrets.token_hex(8)}@example.com",
            "password": f"Ltl!{secrets.token_hex(16)}aA9",
        }
        address = {
            "street": "12 Le Loi",
            "city": "Da Nang",
            "state": "Da Nang",
            "country": "VN",
            "postal_code": "550000",
        }
        payload = {**account, "address": address}
        if settings.address_style == "legacy":
            payload = {
                **account,
                "address": address["street"],
                "city": address["city"],
                "state": address["state"],
                "country": "VN",
                "postcode": "550000",
            }
        response = api.post(settings.api("users/register"), data=payload)
        expect(response).to_be_ok()
        return {**account, "address": address, "id": response.json().get("id")}

    return create


@pytest.fixture(scope="session")
def account(account_factory):
    return account_factory()


@pytest.fixture(scope="session")
def login_state(browser, settings, account, tmp_path_factory):
    """Đăng nhập UI 1 lần/worker/trình duyệt; lưu file storage_state và sessionStorage."""
    folder = tmp_path_factory.mktemp("auth")
    state_file = folder / "storage.json"
    context = browser.new_context(locale="en-US")
    page = context.new_page()
    LoginPage(page, settings).login(account["email"], account["password"])
    page.wait_for_url("**/account", timeout=30000)
    context.storage_state(path=str(state_file))
    # storage_state không lưu sessionStorage: cần bổ sung cho bản BUGGY.
    session = page.evaluate("() => Object.fromEntries(Object.entries(sessionStorage))")
    token = page.evaluate(
        "([storage, key]) => window[storage].getItem(key)",
        [settings.token_storage, settings.token_key],
    )
    context.close()
    if not token:
        pytest.fail("Không lấy được token; kiểm tra TOKEN_STORAGE và TOKEN_KEY")
    return {"file": str(state_file), "session": session, "token": token}


@pytest.fixture
def auth_page(new_context, login_state, settings):
    context = new_context(storage_state=login_state["file"])
    if login_state["session"]:
        from urllib.parse import urlparse

        origin = urlparse(settings.base_url)
        origin = f"{origin.scheme}://{origin.netloc}"
        context.add_init_script(
            f"if (location.origin === {json.dumps(origin)}) {{"
            f"const state = {json.dumps(login_state['session'])};"
            "for (const [key,value] of Object.entries(state)) sessionStorage.setItem(key,value); }"
        )
    return context.new_page()


@pytest.fixture
def auth_api(playwright, login_state):
    context = playwright.request.new_context(
        extra_http_headers={
            "Accept": "application/json",
            "Authorization": f"Bearer {login_state['token']}",
        }
    )
    yield context
    context.dispose()


@pytest.fixture
def empty_attachment(tmp_path):
    path = tmp_path / "attachment.txt"
    path.write_bytes(b"")
    return path


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Chụp ảnh ngay ở thời điểm fail; API lỗi có ảnh trang chứng cứ và log response."""
    outcome = yield
    report = outcome.get_result()
    if report.failed:
        page = item.funcargs.get("auth_page") or item.funcargs.get("page")
        if page and not page.is_closed():
            folder = Path(item.config.getoption("output")) / "failure-screenshots"
            folder.mkdir(parents=True, exist_ok=True)
            name = "".join(c if c.isalnum() or c in "-_" else "_" for c in item.nodeid)
            try:
                page.screenshot(path=str(folder / f"{name[:180]}.png"), full_page=True)
            except Exception:
                pass  # Không che lỗi gốc nếu trình duyệt đã mất kết nối.
