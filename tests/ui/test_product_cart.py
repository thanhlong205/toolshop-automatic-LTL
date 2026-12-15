import re
from decimal import Decimal

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
def test_product_open_displays_correct_details(opened_product):
    """Mục tiêu: chi tiết sản phẩm. Tiền ĐK: mở Combination Pliers. Mong đợi: đúng tên, giá, mô tả."""
    product = opened_product
    expect(product.name).to_contain_text("Combination Pliers")
    expect(product.price).to_have_text(re.compile(r"\d+\.\d{2}"))
    expect(product.description).not_to_be_empty()
    expect(product.quantity).to_have_value("1")


def test_product_increase_button_increments_quantity(opened_product):
    """Mục tiêu: nút cộng. Tiền ĐK: số lượng 1. Mong đợi: bấm cộng thành 2."""
    product = opened_product
    product.increase.click()
    expect(product.quantity).to_have_value("2")


def test_product_decrease_button_decrements_quantity(opened_product):
    """Mục tiêu: nút trừ. Tiền ĐK: số lượng 3. Mong đợi: bấm trừ còn 2."""
    product = opened_product
    product.quantity.fill("3")
    product.decrease.click()
    expect(product.quantity).to_have_value("2")


@pytest.mark.smoke
@pytest.mark.parametrize("quantity", [1, 3])
def test_cart_add_product_preserves_quantity(opened_product, settings, quantity):
    """Mục tiêu: thêm giỏ. Tiền ĐK: tài khoản riêng, giỏ mới. Mong đợi: đúng tên và số lượng."""
    product = opened_product
    product.add_to_cart(quantity)
    expect(product.cart_badge).to_have_text(str(quantity))
    product.open_cart()
    cart = CartPage(product.page, settings)
    expect(cart.titles).to_have_count(1)
    expect(cart.titles.first).to_contain_text("Combination Pliers")
    expect(cart.quantities.first).to_have_value(str(quantity))


def test_cart_line_price_equals_unit_price_times_quantity(opened_product, settings):
    """Mục tiêu: thành tiền. Tiền ĐK: thêm 3 sản phẩm. Mong đợi: thành tiền = đơn giá nhân 3."""
    product = opened_product
    price = Decimal(product.price.inner_text().strip())
    product.add_to_cart(3)
    expect(product.cart_badge).to_have_text("3")
    product.open_cart()
    cart = CartPage(product.page, settings)
    expect(cart.line_prices.first).to_have_text(f"${price * 3:.2f}")


def test_cart_remove_product_empties_cart(opened_product, settings):
    """Mục tiêu: xóa giỏ. Tiền ĐK: giỏ có 1 sản phẩm. Mong đợi: xóa được, không còn dòng."""
    product = opened_product
    product.add_to_cart()
    expect(product.cart_badge).to_have_text("1")
    product.open_cart()
    cart = CartPage(product.page, settings)
    expect(cart.titles).to_have_count(1)
    cart.remove_first()
    expect(cart.titles).to_have_count(0)
