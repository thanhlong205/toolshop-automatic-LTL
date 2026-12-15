import pytest
from playwright.sync_api import expect

pytestmark = [pytest.mark.api, pytest.mark.regression]


@pytest.mark.smoke
def test_status_get_returns_service_information(api, settings):
    """Mục tiêu: sức khỏe API. Tiền ĐK: dịch vụ hoạt động. Mong đợi: 200, version là chuỗi."""
    response = api.get(settings.api("status"))
    expect(response).to_be_ok()
    assert response.status == 200
    assert isinstance(response.json()["version"], str)


@pytest.mark.smoke
def test_products_get_has_valid_json_schema(api, settings):
    """Mục tiêu: schema sản phẩm. Tiền ĐK: có dữ liệu. Mong đợi: phân trang và đúng kiểu tên, giá, id."""
    response = api.get(settings.api("products"))
    expect(response).to_be_ok()
    payload = response.json()
    assert isinstance(payload["data"], list) and payload["data"]
    assert isinstance(payload["total"], int) and payload["total"] > 0
    for product in payload["data"]:
        assert isinstance(product["id"], (str, int))
        assert isinstance(product["name"], str) and product["name"].strip()
        assert isinstance(product["price"], (int, float)) and product["price"] > 0


def test_product_detail_matches_catalog_entry(api, settings):
    """Mục tiêu: chi tiết sản phẩm. Tiền ĐK: danh sách có dữ liệu. Mong đợi: 200, tên và giá khớp."""
    catalog_response = api.get(settings.api("products"))
    expect(catalog_response).to_be_ok()
    products = catalog_response.json()["data"]
    assert products, "Danh sách sản phẩm trống"
    product = products[0]

    detail_response = api.get(settings.api(f"products/{product['id']}"))
    assert detail_response.status == 200, detail_response.text()
    detail = detail_response.json()
    assert detail["name"] == product["name"]
    assert detail["price"] == product["price"]


@pytest.mark.parametrize("keyword", ["pliers", "hammer"])
def test_products_search_returns_matching_names(api, settings, keyword):
    """Mục tiêu: tìm kiếm API. Tiền ĐK: từ khóa tồn tại. Mong đợi: mọi sản phẩm chứa từ khóa."""
    response = api.get(settings.api("products/search"), params={"q": keyword})
    expect(response).to_be_ok()
    products = response.json()["data"]
    assert products and all(keyword in p["name"].casefold() for p in products)


def test_products_sort_returns_ascending_prices(api, settings):
    """Mục tiêu: sort API. Tiền ĐK: nhiều sản phẩm. Mong đợi: giá tăng dần."""
    response = api.get(settings.api("products"), params={"sort": "price,asc"})
    expect(response).to_be_ok()
    prices = [p["price"] for p in response.json()["data"]]
    assert len(prices) > 1 and prices == sorted(prices)


def test_login_post_valid_credentials_returns_token(api, settings, account_factory):
    """Mục tiêu: POST đăng nhập. Tiền ĐK: tài khoản mới riêng. Mong đợi: token chuỗi, bearer."""
    user = account_factory()
    response = api.post(
        settings.api("users/login"), data={"email": user["email"], "password": user["password"]}
    )
    expect(response).to_be_ok()
    payload = response.json()
    assert isinstance(payload["access_token"], str) and payload["access_token"]
    assert payload["token_type"].casefold() == "bearer"


def test_login_post_unknown_account_returns_401(api, settings):
    """Mục tiêu: xác thực sai. Tiền ĐK: email không tồn tại. Mong đợi: 401, không có token."""
    response = api.post(
        settings.api("users/login"),
        data={"email": "ltl-api-nonexistent@example.com", "password": "Wrong!e51bcf4A"},
    )
    expect(response).not_to_be_ok()
    assert response.status == 401, response.text()
    assert not response.json().get("access_token")


def test_user_me_without_token_returns_401(api, settings):
    """Mục tiêu: quyền truy cập. Tiền ĐK: context không token. Mong đợi: 401."""
    response = api.get(settings.api("users/me"))
    expect(response).not_to_be_ok()
    assert response.status == 401, response.text()


@pytest.mark.smoke
def test_user_me_bearer_token_returns_current_user(auth_api, settings, account):
    """Mục tiêu: API có token. Tiền ĐK: phiên đăng nhập riêng. Mong đợi: đúng email và tên."""
    response = auth_api.get(settings.api("users/me"))
    expect(response).to_be_ok()
    payload = response.json()
    assert payload["email"] == account["email"]
    assert payload["first_name"] == account["first_name"]
    assert payload["last_name"] == account["last_name"]


def test_register_empty_payload_returns_validation_errors(api, settings):
    """Mục tiêu: validate đăng ký API. Tiền ĐK: payload rỗng. Mong đợi: 422, lỗi email/password."""
    response = api.post(settings.api("users/register"), data={})
    expect(response).not_to_be_ok()
    assert response.status == 422, response.text()
    payload = response.json()
    errors = payload.get("errors", payload)
    assert "email" in errors and "password" in errors
