import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.catalog_page import CatalogPage

pytestmark = [pytest.mark.ui, pytest.mark.regression]
SEARCH_CASES = json.loads((Path(__file__).parents[2] / "data/search_cases.json").read_text())


@pytest.mark.smoke
def test_catalog_open_displays_products(page, settings):
    """Mục tiêu: tải danh sách. Tiền ĐK: site hoạt động. Mong đợi: tên và giá hiện rõ."""
    catalog = CatalogPage(page, settings)
    catalog.open()
    expect(catalog.names.first).to_be_visible()
    expect(catalog.prices.first).to_contain_text("$")
    assert len(catalog.names.all_text_contents()) > 0


@pytest.mark.smoke
@pytest.mark.parametrize("case", SEARCH_CASES, ids=[c["query"] for c in SEARCH_CASES])
def test_search_keyword_returns_matching_products(page, settings, case):
    """Mục tiêu: tìm từ JSON. Tiền ĐK: có sản phẩm tương ứng. Mong đợi: mọi tên khớp từ."""
    catalog = CatalogPage(page, settings)
    catalog.open()
    catalog.search(case["query"])
    expect(catalog.names.first).to_be_visible()
    names = catalog.names.all_text_contents()
    assert names and all(case["expected"].casefold() in n.casefold() for n in names), names


def test_search_unknown_keyword_displays_empty_state(page, settings):
    """Mục tiêu: tìm không có kết quả. Tiền ĐK: từ không tồn tại. Mong đợi: hiện trạng thái rỗng."""
    catalog = CatalogPage(page, settings)
    catalog.open()
    catalog.search("ltlzzznoproduct987654321")
    expect(catalog.search_term).to_have_text("ltlzzznoproduct987654321")
    expect(catalog.search_results).to_be_attached()
    expect(catalog.names).to_have_count(0)


@pytest.mark.parametrize("sort_value", ["price,asc", "price,desc", "name,asc", "name,desc"])
def test_sort_selected_order_sorts_products(page, settings, sort_value):
    """Mục tiêu: kiểm tra sắp xếp. Tiền ĐK: nhiều sản phẩm. Mong đợi: đúng thứ tự đã chọn."""
    catalog = CatalogPage(page, settings)
    catalog.open()
    expect(catalog.names.first).to_be_visible()
    catalog.sort(sort_value)
    expect(catalog.names.first).to_be_visible()
    field, direction = sort_value.split(",")
    values = (
        catalog.price_values()
        if field == "price"
        else [n.strip().casefold() for n in catalog.names.all_text_contents()]
    )
    assert len(values) > 1
    assert values == sorted(values, reverse=direction == "desc"), values


def test_filter_pliers_category_returns_pliers(page, settings, api):
    """Mục tiêu: lọc Pliers. Tiền ĐK: danh mục tồn tại. Mong đợi: mọi sản phẩm đúng category."""
    catalog = CatalogPage(page, settings)
    catalog.open()
    catalog.filter_category("Pliers")
    expect(catalog.names.first).to_be_visible()
    ids = catalog.cards.evaluate_all("cards => cards.map(c => c.dataset.test.slice(8))")
    assert ids
    for product_id in ids:
        response = api.get(settings.api(f"products/{product_id}"))
        expect(response).to_be_ok()
        assert response.json()["category"]["name"] == "Pliers"


def test_price_slider_maximum_limits_all_prices(page, settings):
    """Mục tiêu: kéo thanh giá. Tiền ĐK: có slider. Mong đợi: mọi giá <= giá max đã kéo."""
    catalog = CatalogPage(page, settings)
    catalog.open()
    expect(catalog.names.first).to_be_visible()
    catalog.set_max_price(30)
    actual_max = int(catalog.max_slider.get_attribute("aria-valuenow"))
    assert 25 <= actual_max <= 35, actual_max
    expect(catalog.names.first).to_be_visible()
    prices = catalog.price_values()
    assert prices and all(price <= actual_max for price in prices), (actual_max, prices)


def test_footer_github_opens_new_tab(page, settings):
    """Mục tiêu: kiểm tra tab mới. Tiền ĐK: footer có GitHub. Mong đợi: mở đúng host, tab cũ còn."""
    catalog = CatalogPage(page, settings)
    catalog.open()
    popup = catalog.open_github()
    popup.wait_for_url("https://github.com/**", wait_until="commit")
    assert popup != page
    expect(page).to_have_url(settings.web())
    popup.close()
