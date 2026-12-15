from pathlib import Path

import pytest
from playwright.sync_api import expect
from pytest_bdd import given, parsers, scenario, then, when

from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage
from pages.product_page import ProductPage

pytestmark = [pytest.mark.bdd, pytest.mark.regression, pytest.mark.ui]


@scenario(
    str(Path(__file__).parents[1] / "features/purchase.feature"),
    "Thanh toán khi nhận hàng với tài khoản riêng",
)
def test_purchase_cash_on_delivery_shows_confirmation():
    """Mục tiêu: mua hàng BDD. Tiền ĐK: tài khoản riêng. Mong đợi: xác nhận thanh toán."""


@given("khách hàng đã đăng nhập và có giỏ hàng mới", target_fixture="catalog")
def fresh_cart(auth_page, settings):
    catalog = CatalogPage(auth_page, settings)
    catalog.open()
    return catalog


@when(parsers.parse('tìm sản phẩm "{product}"'), target_fixture="product_page")
def search_product(catalog, auth_page, settings, product):
    catalog.search(product)
    catalog.open_product(product)
    detail = ProductPage(auth_page, settings)
    expect(detail.name).to_contain_text(product)
    return detail


@when(parsers.parse("thêm {quantity:d} sản phẩm vào giỏ"), target_fixture="cart")
def add_product(product_page, settings, quantity):
    product_page.add_to_cart(quantity)
    expect(product_page.cart_badge).to_have_text(str(quantity))
    product_page.open_cart()
    return CartPage(product_page.page, settings)


@then(parsers.parse('giỏ hàng hiển thị "{product}" với số lượng {quantity:d}'))
def verify_cart(cart, product, quantity):
    expect(cart.titles).to_have_count(1)
    expect(cart.titles.first).to_contain_text(product)
    expect(cart.quantities.first).to_have_value(str(quantity))


@when("thanh toán bằng tiền mặt khi nhận hàng")
def pay(cart):
    cart.proceed_to_payment()
    cart.pay_cash()


@then("hệ thống xác nhận thanh toán thành công")
def confirmation(cart):
    expect(cart.success).to_contain_text("Payment was successful")
