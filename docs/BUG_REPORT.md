# Báo cáo lỗi Toolshop BUGGY

Ngày kiểm chứng: **14/12/2026**, trình duyệt Chromium, cùng bộ test trên PROD và BUGGY công khai. Tài khoản/email ngẫu nhiên của nhóm, dữ liệu đăng ký: first_name `Thanh`, last_name `Long`, city `Da Nang`.

Các lỗi cũng được tái hiện trên BUGGY Docker chính thức trong [CI 49243557501](https://github.com/thanhlong205/toolshop-automatic-LTL/actions/runs/49243557501): 29 test UI, 17 đạt, 12 fail, 0 lỗi setup. Ngày 15/12/2026, bộ đầy đủ 41 test đã xanh trên cả ba trình duyệt PROD tại [CI 49468810578](https://github.com/thanhlong205/toolshop-automatic-LTL/actions/runs/49468810578).

PROD tham chiếu: `reports/prod-chromium-final.xml`, **41/41 đạt**. Bằng chứng BUGGY: ảnh thật trong `docs/screenshots/`; trace và HTML ở `test-results/buggy-chromium-final/`, `reports/buggy-chromium-final.html` trên máy chạy. Báo cáo và trace được gitignore; CI upload vào artifact 7 ngày. Có thể tái tạo bằng lệnh dưới mỗi lỗi.

URL sử dụng từ file `.env.example` và `.env.buggy.example`. Chỉ đổi cấu hình khi chạy, giữ nguyên test/assertion. Tên test là định danh chính xác để tìm trace trong artifact.

## Danh sách lỗi độc lập

| Mã | Chức năng | Hành vi sai | Test phát hiện |
|---|---|---|---|
| BUG-001 | Số lượng sản phẩm | Nút cộng/trừ không thay đổi số lượng | `test_product_increase_button_increments_quantity`, `test_product_decrease_button_decrements_quantity` |
| BUG-002 | Giỏ hàng | Thành tiền dòng luôn $00.00 | `test_cart_line_price_equals_unit_price_times_quantity` |
| BUG-003 | Giỏ hàng | Nút xóa không xóa sản phẩm | `test_cart_remove_product_empties_cart` |
| BUG-004 | Hồ sơ | First name và Last name bị đảo | `test_profile_registered_data_displays_correct_values[first_name/last_name]` |
| BUG-005 | Hồ sơ | City hiển thị “City not found” | `test_profile_registered_data_displays_correct_values[city]` |
| BUG-006 | Bộ lọc | Không áp dụng giới hạn giá tối đa | `test_price_slider_maximum_limits_all_prices` |
| BUG-007 | Đăng nhập | Không báo bắt buộc với email/password trống | `test_login_empty_form_shows_required_errors` |
| BUG-008 | Menu tài khoản | Không hiển thị tên người đã đăng nhập | `test_login_valid_account_displays_account` |
| BUG-009 | Liên hệ | Chọn Customer service nhưng báo thiếu subject | `test_contact_empty_attachment_sends_successfully` |

Cộng/trừ được gom thành một lỗi; hai trường họ/tên đảo cũng chỉ tính một lỗi. Các trường hợp FAIL do cùng nguyên nhân không cộng thêm vào số lỗi độc lập.

## BUG-001 – Nút cộng/trừ số lượng không hoạt động

- Bước: đăng nhập tài khoản riêng → tìm Combination Pliers → mở chi tiết → số lượng 1, bấm cộng. Thử tiếp: điền 3 và bấm trừ.
- Mong đợi: 1 → 2 và 3 → 2.
- Thực tế: vẫn là 1 hoặc 3; ô nhập không thay đổi theo nút.
- PROD: cả hai test đạt. BUGGY: cả hai assertion số lượng thất bại.
- Bằng chứng: [ảnh số lượng](screenshots/BUG-001-quantity.png); trace thư mục `tests-ui-test-product-cart-py-test-product-increase-button-increments-quantity-chromium`.
- Tái hiện: `ENV_FILE=.env.buggy.example pytest -k 'increase_button or decrease_button' --browser chromium`.

## BUG-002 – Thành tiền dòng giỏ bằng 0

- Bước: mở Combination Pliers → đọc đơn giá → thêm số lượng 3 → mở giỏ hàng.
- Mong đợi: thành tiền = đơn giá × 3; tại lượt ghi nhận là $14.15 × 3 = $42.45.
- Thực tế: dòng giỏ hiển thị `$00.00`.
- PROD: cùng phép so sánh Decimal đạt. BUGGY: mong đợi `$42.45`, thực tế `$00.00`.
- Bằng chứng: [ảnh thành tiền](screenshots/BUG-002-line-price.png), [Trace Viewer](screenshots/trace-viewer.png); trace thư mục `tests-ui-test-product-cart-py-test-cart-line-price-equals-unit-price-times-quantity-chromium`.
- Tái hiện: `ENV_FILE=.env.buggy.example pytest -k cart_line_price --browser chromium`.

## BUG-003 – Không xóa được sản phẩm khỏi giỏ

- Bước: thêm 1 Combination Pliers → mở giỏ → bấm biểu tượng xóa.
- Mong đợi: không còn dòng sản phẩm trong giỏ.
- Thực tế: dòng sản phẩm vẫn còn; số dòng vẫn bằng 1 sau khi bấm.
- PROD: xóa được và assertion count=0 đạt. BUGGY: count=1.
- Bằng chứng: [ảnh giỏ sau bấm xóa](screenshots/BUG-003-remove.png); trace thư mục `tests-ui-test-product-cart-py-test-cart-remove-product-empties-cart-chromium`.
- Tái hiện: `ENV_FILE=.env.buggy.example pytest -k cart_remove_product --browser chromium`.

## BUG-004 – Hai trường tên bị đảo

- Bước: đăng ký bằng fixture với first_name=Thanh, last_name=Long → đăng nhập → mở account/profile.
- Mong đợi: First name=Thanh; Last name=Long.
- Thực tế: First name=Long; Last name=Thanh.
- PROD: cả hai giá trị đúng. BUGGY: cả hai giá trị ngược.
- Bằng chứng: [ảnh hồ sơ](screenshots/BUG-004-name.png); trace các case `test_profile_registered_data_displays_correct_values` với first_name/last_name.
- Tái hiện: `ENV_FILE=.env.buggy.example pytest -k profile_registered_data --browser chromium`.

## BUG-005 – Thành phố không hiển thị dữ liệu đã đăng ký

- Bước: đăng ký city=Da Nang → đăng nhập → mở account/profile.
- Mong đợi: ô City là `Da Nang`.
- Thực tế: ô City là `City not found`.
- PROD: hiển thị Da Nang. BUGGY: assertion giá trị thành phố thất bại.
- Bằng chứng: [ảnh City](screenshots/BUG-005-city.png); trace case profile với tham số city.
- Tái hiện: `ENV_FILE=.env.buggy.example pytest -k 'profile_registered_data and city' --browser chromium`.

## BUG-006 – Slider không giới hạn giá tối đa

- Bước: mở trang chủ → đợi sản phẩm → kéo nút giá tối đa về khoảng 30 → đọc giá thực trên slider và toàn bộ giá đang hiển thị.
- Mong đợi: mọi giá <= max thực tế trên slider.
- Thực tế: max=30 nhưng còn sản phẩm giá 48.41 trong danh sách.
- PROD: danh sách tuân theo max. BUGGY: có giá vượt max.
- Bằng chứng: [ảnh bộ lọc giá](screenshots/BUG-006-price-filter.png); trace thư mục `tests-ui-test-catalog-py-test-price-slider-maximum-limits-all-prices-chromium`.
- Tái hiện: `ENV_FILE=.env.buggy.example pytest -k price_slider --browser chromium`.

## BUG-007 – Đăng nhập không kiểm tra trường bắt buộc

- Bước: mở auth/login khi chưa đăng nhập → để email và mật khẩu trống → bấm Login.
- Mong đợi: báo email/password là trường bắt buộc ngay trên form.
- Thực tế: không có thông báo required; form trả về “Invalid email or password”.
- PROD: hai thông báo required xuất hiện. BUGGY: không có kiểm tra bắt buộc tương ứng.
- Bằng chứng: [ảnh form đăng nhập trống](screenshots/BUG-007-validation.png); trace thư mục `tests-ui-test-account-contact-py-test-login-empty-form-shows-required-errors-chromium`.
- Tái hiện: `ENV_FILE=.env.buggy.example pytest -k login_empty_form --browser chromium`.

## BUG-008 – Menu người dùng hiển thị dữ liệu không tìm thấy

- Bước: đăng ký tên Thanh Long → đăng nhập → mở account → xem menu tài khoản trên header.
- Mong đợi: menu hiển thị tên người dùng đã đăng nhập, có chữ Thanh.
- Thực tế: menu hiển thị `User Data not found`.
- PROD: đúng tên. BUGGY: locator tìm được menu nhưng assertion nội dung sai.
- Bằng chứng: [ảnh menu](screenshots/BUG-008-menu.png); trace thư mục `tests-ui-test-account-contact-py-test-login-valid-account-displays-account-chromium`.
- Tái hiện: `ENV_FILE=.env.buggy.example pytest -k login_valid_account --browser chromium`.

## BUG-009 – Contact báo thiếu subject dù đã chọn

- Bước: mở Contact dạng khách → điền Thanh, Long, email riêng → chọn Customer service → nhập nội dung >50 ký tự → upload attachment.txt 0 byte → Send.
- Mong đợi: form hợp lệ và báo gửi liên hệ thành công như PROD.
- Thực tế: Customer service vẫn được chọn nhưng báo `Subject is required`; không có thông báo thành công.
- PROD: cùng dữ liệu và file 0 byte gửi thành công. BUGGY: bị chặn tại subject.
- Bằng chứng: [ảnh Contact](screenshots/BUG-009-contact.png); trace thư mục `tests-ui-test-account-contact-py-test-contact-empty-attachment-sends-successfully-chromium`.
- Tái hiện: `ENV_FILE=.env.buggy.example pytest -k contact_empty_attachment --browser chromium`.

## Phân loại các lỗi khác và khác biệt môi trường

- **Không tính riêng:** BDD dừng ở chọn thanh toán do BUGGY thiếu option cash-on-delivery. Có trace trong artifact nhưng không cộng vào bảng chín lỗi để tránh phụ thuộc khác biệt tính năng giữa hai bản.
- **Không tính:** bản test ban đầu tính tâm slider sai nên kéo về 21 thay vì 30. Đã sửa thao tác chuột; báo cáo BUG-006 chỉ sử dụng lượt max=30 và sản phẩm vượt max thật.
- **Không tính:** bản cũ dùng `nav-menu`/`no-results` trong khi BUGGY dùng menu tên khác và container rỗng không có chiều cao. Locator đã được điều chỉnh để kiểm tra cùng hành vi; không lấy khác tên test ID làm bằng chứng lỗi.
- **Theo dõi, chưa cộng:** tìm kiếm BUGGY có lúc hiện lại danh sách ban đầu. Đã bổ sung chờ danh sách tải xong trước tìm kiếm; cần đọc trace sau thay đổi để phân biệt race của ứng dụng và đồng bộ trong test.
- **Hạ tầng:** Firefox trên máy Mac của phiên làm việc gặp lỗi mở profile (sandbox extension); không tính là bug Toolshop. Kết quả Firefox cần lấy từ job Linux CI.
- **Hạ tầng:** lỗi kết nối reset khi container đang khởi động đã được xử lý bằng retry có deadline ở script chờ dịch vụ; không dùng time.sleep trong test.
- **Dữ liệu công khai thay đổi:** lượt chạy sau đó API BUGGY trả `total: 0`, `data: []`, danh mục cũng không hiển thị. Xem [JSON phản hồi](buggy-empty-catalog-2026-12-14.json) và [ảnh danh sách trống](screenshots/infra-buggy-empty-catalog.png). Không tính các FAIL phát sinh vì mất dữ liệu vào chín lỗi trên. CI tự dựng DB riêng để tránh phụ thuộc dữ liệu công khai.
- **Cấu hình bắt buộc:** BUGGY dùng hash route, địa chỉ dạng cũ và sessionStorage; fixture xử lý trước khi chạy test. Không dùng endpoint carts vì BUGGY chưa có.

Không sửa assertion, thêm xfail hoặc đánh dấu skip để biến lỗi BUGGY thành PASS.
