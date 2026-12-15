Feature: Mua dụng cụ trên Toolshop
  Người mua tìm sản phẩm, chọn số lượng và thanh toán đơn hàng.

  Scenario Outline: Thanh toán khi nhận hàng với tài khoản riêng
    Given khách hàng đã đăng nhập và có giỏ hàng mới
    When tìm sản phẩm "<product>"
    And thêm <quantity> sản phẩm vào giỏ
    Then giỏ hàng hiển thị "<product>" với số lượng <quantity>
    When thanh toán bằng tiền mặt khi nhận hàng
    Then hệ thống xác nhận thanh toán thành công

    Examples:
      | product            | quantity |
      | Combination Pliers | 1        |
      | Combination Pliers | 2        |
