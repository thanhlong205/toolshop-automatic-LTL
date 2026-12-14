import pytest
from playwright.sync_api import expect

from pages.catalog_page import CatalogPage
from pages.product_page import ProductPage


@pytest.fixture
def opened_product(auth_page, settings):
    catalog = CatalogPage(auth_page, settings)
    catalog.open()
    catalog.search("Combination Pliers")
    expect(catalog.names.first).to_be_visible()
    catalog.open_product("Combination Pliers")
    product = ProductPage(auth_page, settings)
    expect(product.quantity).to_be_visible()
    return product
