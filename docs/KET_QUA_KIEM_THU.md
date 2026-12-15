# Kết quả kiểm chứng

Ngày thực hiện: **14–15/12/2026**. Số liệu lấy từ pytest/JUnit và GitHub Actions, không giả lập kết quả.

## Website công khai trên máy cá nhân

| Phạm vi | Trình duyệt | Kết quả đã quan sát |
|---|---|---|
| Toàn bộ UI + API + BDD | Chromium | **41 đạt, 0 lỗi**, 74,56 giây |
| Toàn bộ UI | WebKit | **29 đạt, 0 lỗi** |
| Mở Firefox trên máy Mac của phiên làm việc | Firefox | Trình duyệt không mở được profile do sandbox extension của macOS; dùng job Linux CI để xác minh |
| Toàn bộ trên BUGGY | Chromium | Có lỗi nghiệp vụ, xem BUG_REPORT; không coi các FAIL là PASS |

Lượt PROD đầy đủ lưu trong `reports/prod-chromium-final.html` và `.xml`. WebKit được chạy cùng Firefox trong `reports/prod-other-browsers.xml`: 29 test WebKit đạt, 29 test Firefox lỗi khởi tạo trình duyệt, không phải 29 lỗi nghiệp vụ.

![Báo cáo pytest-html: 41 đạt](screenshots/prod-html.png)

Các test được chỉnh cách chờ/locator sau lượt đầy đủ được chạy lại riêng. Khi cần tái tạo báo cáo:

Lượt BUGGY công khai về sau gặp tình trạng API trả total=0, không có sản phẩm. Có JSON/ảnh chứng cứ trong BUG_REPORT; các FAIL của lượt mất dữ liệu không dùng làm số lỗi nghiệp vụ. Chín lỗi báo cáo lấy từ lượt trước khi dữ liệu biến mất.

```bash
pytest -n 2 --browser chromium --html=reports/prod.html --self-contained-html \
  --junitxml=reports/prod.xml --output=test-results/prod
ENV_FILE=.env.buggy.example pytest -n 2 --browser chromium \
  --html=reports/buggy.html --self-contained-html \
  --junitxml=reports/buggy.xml --output=test-results/buggy
```

## Demo Docker trên máy Mac

Ngày 15/12/2026, website công cộng có Combination Pliers hết hàng và khóa ô quantity. Lượt đó dừng ở bước nhập số lượng, chưa tới assertion tính tiền. Để demo chủ động dữ liệu, dự án bổ sung `scripts/demo.sh` dựng PROD Docker riêng và chuẩn bị tồn kho thật bằng `scripts/demo_stock.php`.

Đã chạy trực tiếp trên máy Mac, Chromium:

| Lệnh | Đạt | Fail / Error / Skip | Thời gian JUnit |
|---|---:|---:|---:|
| `bash scripts/demo.sh cart` | 1 | 0 / 0 / 0 | 9,888 giây |
| `bash scripts/demo.sh smoke` | 11 | 0 / 0 / 0 | 5,918 giây |
| `bash scripts/demo.sh all` | 41 | 0 / 0 / 0 | 18,713 giây |
| `bash scripts/demo.sh bdd` | 2 | 0 / 0 / 0 | 17,640 giây |

Lượt cart và BDD chạy có cửa sổ trình duyệt. Đã đặt thử kho bằng 0 để xác minh `check` báo hết hàng, rồi chạy `stock` khôi phục thành 100. Không mock API, không thay test/assertion để tạo kết quả đạt. Gateway Nginx đóng gói cấu hình vào image, không cần bind mount file Desktop của macOS.

Số liệu trích từ JUnit tại [demo-verification.json](demo-verification.json). HTML/JUnit đầy đủ có trên máy trong `reports/demo/`. Xem [hướng dẫn từng file/dòng](THUC_HANH_DEMO_VA_VAN_DAP.md) để thực hành demo và vấn đáp.

![Báo cáo thật của lượt Docker local: 41 PASS](screenshots/demo-local-prod.png)

## CI trên GitHub

Ngày 15/12/2026, [CI đầy đủ UI/API/BDD](https://github.com/thanhlong205/toolshop-automatic-LTL/actions/runs/49468810578) đã đạt:

| Trình duyệt | Tổng test | Đạt | Fail / Error / Skip |
|---|---:|---:|---:|
| Chromium | 41 | 41 | 0 / 0 / 0 |
| Firefox | 41 | 41 | 0 / 0 / 0 |
| WebKit | 41 | 41 | 0 / 0 / 0 |

Số liệu trích từ ba file JUnit, lưu tóm tắt tại [verification.json](verification.json). Như vậy lỗi Firefox khởi tạo trên máy Mac không xuất hiện trên runner Linux CI.

Theo dõi kết quả mới nhất ở [workflow Kiểm thử Toolshop](https://github.com/thanhlong205/toolshop-automatic-LTL/actions/workflows/ci.yml). Ba job PROD là kiểm tra bắt buộc; BUGGY được phép FAIL và cần xem báo cáo để phân loại.

Phần UI đã đạt cả Chromium, Firefox và WebKit tại [lượt CI 49243557501](https://github.com/thanhlong205/toolshop-automatic-LTL/actions/runs/49243557501). Nhánh main yêu cầu quality và ba job PROD xanh, bắt buộc PR và cấm force-push/xóa nhánh.

![GitHub Actions: ba trình duyệt PROD đạt](screenshots/ci-three-browsers.png)

Các lượt lỗi khởi động Docker trước khi hoàn thiện cấu hình vẫn được giữ trong lịch sử, không dùng làm kết quả đạt. CI tải mã nguồn chính thức theo SHA, dựng DB/API/UI rồi chạy cùng bộ test.

## Trace Viewer thực tế

Ảnh dưới lấy từ trace `test_cart_line_price_equals_unit_price_times_quantity` trên BUGGY: đang chọn assertion mong đợi $42.45 trong khi thành tiền UI là $00.00.

![Trace Viewer lỗi thành tiền](screenshots/trace-viewer.png)

Mở `trace.zip` tương ứng bằng `playwright show-trace`. Có timeline, DOM snapshot, network, source và thông báo assertion. Trace/report đầy đủ không commit vào repo; artifact CI giữ 7 ngày, cần tải trước khi hết hạn hoặc chạy lại workflow.

## Kiểm tra mã nguồn

`ruff check .` và `ruff format --check .` đều đạt. Không có `time.sleep()` trong test; không dùng requests; URL ứng dụng/API lấy từ cấu hình. Không thêm xfail/skip cho lỗi BUGGY.
