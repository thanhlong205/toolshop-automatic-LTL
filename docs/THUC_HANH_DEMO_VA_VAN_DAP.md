# Thực hành demo và giải thích code

Tài liệu dành cho Lý Thành Long đọc cùng mã nguồn. Mục tiêu là tự thao tác và giải thích được từng bước, không học thuộc kết quả PASS. Các đường dẫn và dòng dưới đây ứng với mã nguồn hiện tại; khi sửa file, số dòng có thể thay đổi.

## 1. Chuẩn bị trước buổi thi

Mở Docker Desktop, đợi Docker chạy. Trong Terminal tại thư mục dự án, chạy từng dòng:

```bash
bash scripts/demo.sh up
bash scripts/demo.sh check
bash scripts/demo.sh cart
bash scripts/demo.sh smoke
```

Lần dựng đầu tải image/thư viện nên cần làm từ trước. `up` khởi động bản Toolshop PROD chính thức ở `http://localhost:4200`, API ở `http://localhost:8091`, rồi đặt kho Combination Pliers thành 100 trong database demo. Website công cộng và `.env` hiện có không bị sửa. `check` in địa chỉ, tên, giá và trạng thái còn hàng trước khi chạy test.

| Lệnh | Mục đích | Kết quả cần xem |
|---|---|---|
| `bash scripts/demo.sh cart` | Mở trình duyệt, mua 3 chiếc và kiểm tra thành tiền | 1 passed; HTML `reports/demo/cart.html` |
| `bash scripts/demo.sh smoke` | Kiểm tra nhanh các chức năng quan trọng | 11 passed, 30 deselected |
| `bash scripts/demo.sh api` | Chạy nhóm API | 10 passed |
| `bash scripts/demo.sh bdd` | Mua hàng theo hai dòng Examples, có trình duyệt | 2 passed |
| `bash scripts/demo.sh all` | Chạy toàn bộ bộ test trên Chromium | 41 passed |
| `bash scripts/demo.sh stock` | Đặt lại tồn kho thật thành 100 trong DB demo | In tên sản phẩm và stock=100 |
| `bash scripts/demo.sh stop` | Dừng, gỡ container riêng của demo khi dùng xong | Các container demo dừng |

Các con số ở bảng là kết quả mong đợi với bộ test hiện tại. Kết quả thực tế phải đọc Terminal/HTML của lần chạy. Mỗi lệnh test lưu HTML/JUnit vào `reports/demo/`; ảnh và trace khi lỗi nằm ở `test-results/demo/<lệnh>/`. Báo cáo cùng tên được thay thế ở lần chạy kế tiếp.

Nếu có lỗi hết hàng, chạy `stock`, rồi chạy lại test. Nếu không kết nối được localhost, chạy lại `up`. Nếu cổng 4200 hoặc 8091 đang có ứng dụng khác dùng, xử lý ứng dụng đó trước; các cổng này cũng được frontend Toolshop sử dụng.

## 2. Mở đúng file, đúng dòng trên Mac

Trong VS Code hoặc IDE đang dùng:

1. Nhấn **Command + P**.
2. Dán đường dẫn kèm số dòng, ví dụ `tests/ui/test_product_cart.py:51`.
3. Nhấn Enter. IDE sẽ mở ngay hàm cần đọc.

Chuẩn bị sẵn các tab theo thứ tự sau:

| Thứ tự | Dán vào Command + P | Mục đích |
|---|---|---|
| 1 | `tests/ui/test_product_cart.py:51` | Test tính thành tiền |
| 2 | `tests/ui/conftest.py:9` | Tìm và mở sản phẩm trước test |
| 3 | `pages/product_page.py:7` | Locator và thao tác thêm giỏ |
| 4 | `pages/cart_page.py:7` | Locator của dòng giỏ hàng |
| 5 | `conftest.py:20` | Đăng ký `data-test` và timeout assertion |
| 6 | `conftest.py:78` | Đăng nhập một lần, lưu phiên |
| 7 | `pytest.ini:4` | Trace, screenshot và marker |
| 8 | `scripts/demo_stock.php:12` | Code chuẩn bị tồn kho thật trong Docker |
| 9 | `tests/api/test_api.py:17` | Test dữ liệu sản phẩm bằng API |
| 10 | `tests/ui/test_mocking.py:30` | Test giao diện với dữ liệu mock |
| 11 | `tests/bdd/features/purchase.feature:4` | Kịch bản BDD |
| 12 | `.github/workflows/ci.yml:13` | CI trên ba trình duyệt |

## 3. Giải thích kỹ test thành tiền

Mở `tests/ui/test_product_cart.py:51`:

```python
def test_cart_line_price_equals_unit_price_times_quantity(opened_product, settings):
    product = opened_product
    price = Decimal(product.price.inner_text().strip())
    product.add_to_cart(3)
    expect(product.cart_badge).to_have_text("3")
    product.open_cart()
    cart = CartPage(product.page, settings)
    expect(cart.line_prices.first).to_have_text(f"${price * 3:.2f}")
```

| Dòng | Đọc hiểu và chỉ vào code |
|---|---|
| 51 | Khai báo test; Pytest cung cấp hai fixture `opened_product` và `settings` trước khi chạy thân hàm. |
| 53 | `product` là đối tượng ProductPage đã được fixture mở sẵn. |
| 54 | Đọc đơn giá đang hiện trên trang, bỏ khoảng trắng, đổi sang Decimal để tính tiền. Không gán cứng 14.15. |
| 55 | Gọi thao tác nhập số lượng 3 rồi bấm thêm giỏ. |
| 56 | Kiểm tra huy hiệu giỏ hiển thị 3; assertion không đạt thì dừng tại đây. |
| 57 | Bấm biểu tượng giỏ hàng. |
| 58 | Tạo CartPage dùng cùng tab trình duyệt để truy cập các locator giỏ. |
| 59 | Kiểm tra thành tiền của dòng sản phẩm bằng đơn giá nhân 3, định dạng hai chữ số thập phân. |

### Ba câu phải tự trả lời

**Test kiểm tra gì?**

> Em kiểm tra khi thêm 3 chiếc của một sản phẩm vào giỏ thì số lượng trên huy hiệu là 3, và thành tiền của dòng sản phẩm bằng đơn giá nhân 3.

**Vì sao dùng locator đó?**

Mở `pages/cart_page.py:10`:

```python
self.line_prices = page.get_by_test_id("line-price")
```

Sau đó mở `conftest.py:22`:

```python
playwright.selectors.set_test_id_attribute("data-test")
```

> Em chọn ô có thuộc tính `data-test="line-price"`. Thuộc tính này định danh đúng thành tiền của từng dòng và ít phụ thuộc cách trình bày hơn CSS theo vị trí. `first` lấy dòng đầu tiên; trong test, giỏ mới chỉ được thêm một loại sản phẩm. Ba chiếc cùng loại vẫn nằm trên một dòng. Ô này khác với tổng tiền của toàn giỏ.

**Dựa vào đâu kết luận PASS/FAIL?**

> Em dùng `expect(...).to_have_text(...)` so sánh nội dung thực tế với giá mong đợi. Ví dụ đơn giá 14.15, số lượng 3 thì phải hiện `$42.45`. Đúng và các bước trước không lỗi thì PASS. Nếu ô hiện `$00.00` và không đổi trong timeout thì FAIL ở assertion tính tiền.

`f"${price * 3:.2f}"`: `price * 3` tính tiền; `.2f` lấy hai chữ số sau dấu chấm; `$` là ký hiệu tiền trong nội dung UI.

**Phân biệt lỗi đã gặp:** nếu ô quantity có `disabled` và trang báo Out of stock, `fill("3")` không thực hiện được. Test FAIL trước khi tới dòng 59; chưa có bằng chứng lỗi tính tiền. Trên BUGGY đã có bằng chứng riêng về thành tiền `$00.00`, trong khi tổng giỏ vẫn đúng `$42.45`.

### Nhấn vào hàm để lần theo thao tác

Mở `pages/product_page.py:15`:

```python
def add_to_cart(self, quantity=1):
    self.quantity.fill(str(quantity))
    self.add_button.click()
```

`quantity=1` là giá trị mặc định nếu không truyền tham số; gọi `(3)` thì dùng 3. `fill` nhận chuỗi nên đổi số sang `str`. Hai locator được khai báo ở dòng 10 và 13:

```python
self.quantity = page.get_by_test_id("quantity")
self.add_button = page.get_by_test_id("add-to-cart")
```

ProductPage chứa cách thao tác; test chứa điều kiện mong đợi. Khi nút đổi test ID, sửa locator trong POM thay vì đi sửa từng test.

### Nếu cô bảo đổi số lượng mua từ 3 thành 5

Trong test ở dòng 51, dùng một biến chung cho thao tác và giá mong đợi:

```python
quantity = 5
product = opened_product
price = Decimal(product.price.inner_text().strip())
product.add_to_cart(quantity)
expect(product.cart_badge).to_have_text(str(quantity))
product.open_cart()
cart = CartPage(product.page, settings)
expect(cart.line_prices.first).to_have_text(f"${price * quantity:.2f}")
```

Đây là ví dụ để tự luyện khi cô yêu cầu sửa code. Cần đổi cả dữ liệu thao tác và kết quả mong đợi; chỉ sửa `add_to_cart(5)` nhưng vẫn nhân giá với 3 sẽ khiến test sai. Kho demo phải có ít nhất 5 chiếc.

## 4. Fixture chạy trước test như thế nào?

Mở `tests/ui/conftest.py:9`. Fixture `opened_product` nhận `auth_page` và `settings`, mở trang chủ, tìm Combination Pliers, bấm vào sản phẩm, chờ ô quantity xuất hiện rồi trả ProductPage về test. `to_be_visible()` chỉ kiểm tra hiển thị, không bảo đảm ô được bật hoặc sản phẩm còn hàng.

Mở **conftest.py ở gốc**, không nhầm với file trong `tests/ui/`:

| Chỗ mở | Vai trò |
|---|---|
| `conftest.py:38` | `account_factory` đăng ký tài khoản test có email/mật khẩu ngẫu nhiên bằng API. |
| `conftest.py:78` | `login_state` scope session đăng nhập UI một lần trong từng worker/trình duyệt, lưu file storage_state. |
| `conftest.py:100` | `auth_page` scope function tạo context mới cho từng test từ phiên đăng nhập đã lưu. |
| `conftest.py:116` | `auth_api` tạo APIRequestContext với Bearer token. |
| `tests/ui/conftest.py:9` | `opened_product` chuẩn bị trang sản phẩm cho nhóm test giỏ/chi tiết. |

Luồng của test giỏ: cấu hình → đăng ký tài khoản/đăng nhập → context riêng → mở sản phẩm → chạy các bước trong test → kiểm chứng → đóng context. Storage được lưu trước khi mua nên không chép giỏ hàng của test trước vào test sau.

> “Fixture là bước chuẩn bị mà Pytest tự cung cấp dựa theo tên tham số của hàm test. Session dùng lại trong một phiên/worker; function chạy riêng cho mỗi test.”

## 5. Nếu cô yêu cầu thêm code cho kho có hàng

Mở `scripts/demo_stock.php:12`:

```php
$product = App\Models\Product::where('name', 'Combination Pliers')->firstOrFail();
$product->stock = 100;
$product->save();
```

Đây là PHP vì backend Toolshop viết bằng Laravel/PHP; phần kiểm thử vẫn viết bằng Python. Ba dòng lần lượt tìm sản phẩm theo tên, gán tồn kho 100, lưu thật vào database. Script còn xóa cache sau khi lưu để lần đọc tiếp nhận dữ liệu mới. Code được chạy bên trong container API của project Docker demo bằng:

```bash
bash scripts/demo.sh stock
```

> “Em chuẩn bị dữ liệu ở database của môi trường riêng trước khi test. Em không sửa ô nhập bằng JavaScript, không đổi phép so sánh để test xanh và không cập nhật kho trên website công cộng. Nếu cô yêu cầu mock, em viết test mock riêng để kiểm tra UI; mock không chứng minh database đã có hàng.”

## 6. Ba câu cho các nhóm test khác

| Test / chỗ mở | Kiểm tra gì? | Vì sao chọn locator / dữ liệu này? | PASS/FAIL dựa vào đâu? |
|---|---|---|---|
| `tests/ui/test_catalog.py:14` | Trang chủ có danh sách sản phẩm. | CatalogPage dùng `product-name` và `product-price`. | Tên hiển thị, giá có `$`, danh sách có phần tử. |
| `tests/ui/test_catalog.py:25` | Tìm kiếm theo dữ liệu JSON. | Ô `search-query`, nút `search-submit`, tên `product-name`; dữ liệu ở `data/search_cases.json`. | Có kết quả và mọi tên chứa từ mong đợi, không phân biệt hoa/thường. |
| `tests/ui/test_catalog.py:35` | Từ khóa không tồn tại trả danh sách rỗng. | `search-term`, `search_completed` xác nhận trạng thái tìm kiếm. | Hiện đúng từ đã tìm và không còn tên sản phẩm. |
| `tests/ui/test_catalog.py:46` | Sắp xếp giá/tên tăng hoặc giảm. | Select `sort` là bộ điều khiển sắp xếp, không chọn từng thẻ theo vị trí. | Danh sách đọc được bằng kết quả `sorted(...)` theo chiều đã chọn. |
| `tests/ui/test_catalog.py:63` | Lọc danh mục Pliers. | Nhãn checkbox “Pliers”; ID được lấy động từ thẻ sản phẩm. | Có sản phẩm và API chi tiết xác nhận mọi category là Pliers. |
| `tests/ui/test_catalog.py:77` | Kéo thanh giá giới hạn mọi giá sản phẩm. | CSS `.ngx-slider-pointer-max` cho tay nắm slider do thư viện sinh ra. | Tay nắm gần mức 30; tất cả giá không vượt giá trị slider thực tế. |
| `tests/ui/test_catalog.py:90` | Link GitHub mở tab mới. | CSS footer + href github vì footer cũ không có test ID phù hợp. | Có popup tới GitHub, tab ban đầu giữ URL cũ. |
| `tests/ui/test_product_cart.py:13` | Chi tiết có đúng tên, giá, mô tả và số lượng ban đầu. | ProductPage gom `product-name`, `unit-price`, `product-description`, `quantity`. | Tên chứa Combination Pliers, giá đúng mẫu, mô tả không rỗng, quantity là 1. |
| `tests/ui/test_product_cart.py:22` và `:29` | Nút cộng/trừ thay đổi số lượng. | `increase-quantity`, `decrease-quantity` định danh đúng hai nút. | Sau thao tác, input quantity có giá trị 2. |
| `tests/ui/test_product_cart.py:39` | Thêm giỏ giữ đúng số lượng 1 hoặc 3. | Dùng test ID của huy hiệu, tên và quantity trong giỏ. | Huy hiệu đúng; giỏ một dòng, đúng tên và số lượng của bộ dữ liệu. |
| `tests/ui/test_product_cart.py:62` | Xóa sản phẩm khỏi giỏ. | POM gom locator nút xóa và `product-title`. | Trước xóa có một dòng; sau xóa không còn dòng. |
| `tests/ui/test_account_contact.py:12` | Tài khoản đã đăng nhập truy cập được account. | `page-title` và menu người dùng. | Hiện My account, menu hiện và chứa tên tài khoản riêng. |
| `tests/ui/test_account_contact.py:21` và `:30` | Đăng nhập thiếu/sai dữ liệu bị từ chối. | Locator ô email, password, submit và từng vùng thông báo lỗi. | Form trống hiện required; tài khoản không tồn tại hiện lỗi và không có menu đã đăng nhập. |
| `tests/ui/test_account_contact.py:39` | Hồ sơ hiện đúng tên, họ, thành phố đã đăng ký. | `first-name`, `last-name`, `city` ứng với từng trường. | `to_have_value` bằng đúng dữ liệu fixture, không phải bằng chính dữ liệu đọc lại từ UI. |
| `tests/ui/test_account_contact.py:47` | Form liên hệ trống được kiểm tra bắt buộc. | `first-name-error`, `message-error` ứng với lỗi của từng trường. | Các vùng lỗi chứa required. |
| `tests/ui/test_account_contact.py:56` | Gửi liên hệ kèm TXT 0 byte. | `attachment` là input upload; `set_input_files` chọn file tạm do fixture tạo. | Sau gửi, vùng thành công chứa Thanks for your message. |

Các số dòng chỉ giúp tìm nhanh; luôn kiểm tra tên hàm khi mở file.

### API: không có locator giao diện

Mở `tests/api/test_api.py:17`:

> “Em gọi GET products và kiểm tra cấu trúc JSON: data là danh sách không rỗng, total là số nguyên dương; mỗi sản phẩm có ID, tên và giá đúng kiểu. Đây là API test nên chọn endpoint và khóa JSON thay vì locator DOM. PASS khi response thành công và tất cả assertion đúng.”

Mở `tests/api/test_api.py:78`:

> “Em gọi users/me bằng context có Bearer token, rồi đối chiếu email và tên với tài khoản do fixture đăng ký. Response 200 nhưng trả nhầm người vẫn FAIL.”

Mở `tests/api/test_api.py:70`: chưa có token thì mong đợi 401. **Response lỗi có thể là kết quả đúng của test âm**; PASS/FAIL do khớp mong đợi, không do mọi request phải trả 200.

### Mock: kiểm tra UI phản ứng với dữ liệu đã kiểm soát

Mở `tests/ui/test_mocking.py:30`:

> “Em đăng ký route trước khi mở trang và trả JSON có data rỗng cho endpoint products. Sau khi trang tải, em kiểm tra vùng danh sách và bộ sắp xếp còn tồn tại, số tên sản phẩm bằng 0. Test này chứng minh UI xử lý danh sách rỗng, không chứng minh API thật đang trả rỗng.”

Mở `tests/ui/test_mocking.py:9`: chặn request ảnh bằng `route.abort()`, sau đó kiểm tra tên vẫn hiện và ảnh có naturalWidth bằng 0. Chỉ nhìn thấy chữ không đủ kết luận ảnh đã bị chặn; test còn kiểm tra có request ảnh bị chặn.

### BDD: một kịch bản, hai bộ dữ liệu

Mở `tests/bdd/features/purchase.feature:4`, rồi `tests/bdd/step_defs/test_purchase.py:22`:

> “Given chuẩn bị khách hàng và giỏ mới. When tìm, thêm sản phẩm và thanh toán. Then kiểm tra giỏ và thông báo thành công. Hai dòng Examples lần lượt mua 1 và 2 chiếc, tạo hai lượt chạy. Step dùng lại ProductPage/CartPage, không chép locator vào feature.”

Các assertion giỏ ở dòng 48–50; assertion xác nhận thanh toán ở dòng 61. Chỉ bấm nút xong chưa đủ để PASS.

## 7. Kịch bản trình bày 10 phút

| Thời gian | Làm gì? | Câu gợi ý |
|---|---|---|
| 0–1 phút | Mở README, giới thiệu mục tiêu. | “Đồ án xây dựng bộ kiểm thử tự động cho Toolshop bằng Python, Playwright và Pytest để phát hiện lỗi khi thay đổi hệ thống.” |
| 1–3 phút | Mở test thành tiền → ProductPage → CartPage. | Trả lời ba câu ở mục 3; chỉ trực tiếp từng locator và assertion. |
| 3–4 phút | Chạy `bash scripts/demo.sh cart`. | “Đây là PROD Docker riêng, có kho thật; test thêm 3 chiếc và kiểm tra thành tiền.” |
| 4–5 phút | Mở root conftest và chạy smoke nếu còn thời gian. | “Fixture tạo tài khoản riêng, dùng lại đăng nhập nhưng tạo context mới cho mỗi test.” |
| 5–6 phút | Mở API test và BDD feature/Then. | Giải thích response/schema/token, hai dòng Examples và phép kiểm tra kết quả. |
| 6–7 phút | Mở mock test. | “Dữ liệu mock dùng để kiểm tra UI trong tình huống có kiểm soát.” |
| 7–9 phút | Mở CI và bằng chứng BUG-002 đã lưu. | “Cùng test trên BUGGY phát hiện thành tiền từng dòng sai. Tổng giỏ bên dưới vẫn đúng; đây là hai ô khác nhau.” |
| 9–10 phút | Nêu kết quả đã xác minh, phần đã làm và AI hỗ trợ. | Phân biệt 41 trường hợp với 123 lượt trên ba trình duyệt; mô tả đúng đóng góp thực tế. |

Mở sẵn Actions, báo cáo HTML và ảnh BUG-002 trước buổi thi. Nếu dùng Trace Viewer, nói rõ đó là bản ghi của một lần chạy trước; nút Play phát lại bản ghi, không chạy lại test. Trace cũ từ CI chỉ dùng được khi đã tải trước thời hạn artifact.

## 8. Tự luyện trước khi gặp cô

1. Đóng tài liệu, tự mở đúng bốn file: test giỏ, fixture UI, ProductPage, CartPage.
2. Đọc test thành tiền bằng lời, chỉ được dòng nào tạo hành động và dòng nào kiểm chứng.
3. Giải thích vì sao `get_by_test_id` tìm `data-test` thay vì mặc định `data-testid` trong dự án này.
4. Tự tính 14.15 × 3 và chỉ đúng ô line-price; phân biệt với cart-total.
5. Chạy `cart`, đọc báo cáo thật và phân biệt selected/deselected/failed.
6. Mở một API test; giải thích vì sao mong đợi 401 vẫn có thể PASS.
7. Mở feature BDD; chỉ ra hai dòng Examples và step Then kết luận thành công.
8. Giải thích được vì sao kho bằng 0 làm test dừng ở fill, trước phép kiểm tra tiền.

Nếu chưa trả lời được một ý, mở lại đúng file ở bảng mục 2 hoặc 6 và tự chạy phần liên quan. Tiếp tục ôn 30 câu trong [ON_TAP_VAN_DAP.md](ON_TAP_VAN_DAP.md).
