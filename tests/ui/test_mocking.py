import pytest
from playwright.sync_api import expect

from pages.catalog_page import CatalogPage

pytestmark = [pytest.mark.ui, pytest.mark.regression, pytest.mark.mocking]


def test_route_block_images_keeps_catalog_usable(page, settings):
    """Mục tiêu: chặn ảnh. Tiền ĐK: route trước navigation. Mong đợi: ảnh bị chặn, tên vẫn hiện."""
    blocked = []

    def block_image(route):
        if route.request.resource_type == "image":
            blocked.append(route.request.url)
            route.abort()
        else:
            route.continue_()

    page.route("**/*", block_image)
    catalog = CatalogPage(page, settings)
    catalog.open()
    expect(catalog.names.first).to_be_visible()
    image = catalog.cards.first.locator("img").first
    expect(image).to_be_visible()
    assert blocked
    assert image.evaluate("el => el.naturalWidth") == 0


def test_route_empty_products_displays_empty_state(page, settings):
    """Mục tiêu: mock JSON rỗng. Tiền ĐK: chặn endpoint products. Mong đợi: không sản phẩm, có no-results."""
    payload = {
        "data": [],
        "current_page": 1,
        "last_page": 1,
        "per_page": 9,
        "total": 0,
        "from": None,
        "to": None,
    }
    page.route(settings.api("products") + "?*", lambda route: route.fulfill(json=payload))
    page.route(settings.api("products"), lambda route: route.fulfill(json=payload))
    catalog = CatalogPage(page, settings)
    catalog.open()
    expect(catalog.results_container).to_be_attached()
    expect(catalog.sort_select).to_be_visible()
    expect(catalog.names).to_have_count(0)
