# Đối chiếu yêu cầu cô giao

| Mục | Phần triển khai / nơi kiểm tra |
|---|---|
| 3.1 POM | `pages/`; BasePage; locator thuộc tính; assertion trong test/Then; fixture đăng ký data-test |
| 3.2 UI | 21 kịch bản UI, 29 lượt chạy; đủ danh sách/tìm, lọc, chi tiết, giỏ, xác thực, liên hệ/tài khoản; có slider/upload 0 byte/tab mới |
| 3.3 Data-driven | JSON search; parametrize sắp xếp/số lượng/hồ sơ/API; Examples BDD |
| 3.4 Fixture/marker | Session + function; tài khoản riêng; login_state lưu file; auth_page tạo context mới; 6 marker, chạy smoke |
| 3.5 API | 9 kịch bản, 10 lượt chạy; APIRequestContext, GET/POST, 401/422, schema, Bearer |
| 3.6 Route | 2 test page.route: chặn ảnh; trả products rỗng và kiểm tra UI |
| 3.7 BDD | purchase.feature có Scenario Outline/Examples; pytest-bdd gọi POM; kiểm tra thanh toán |
| 3.8 Git | Repo công khai; main có protection và required checks; PR kèm mô tả/CI; đã ghi hai thành viên, CamLeVan còn cần tự thực hiện phần việc và có commit thật |
| 3.9 Actions | push main, pull_request, workflow_dispatch; 3 browser; ubuntu-latest; fail-fast false; Toolshop Docker chính thức |
| 3.10 Artifact | pytest-html self-contained; JUnit; retain-on-failure; screenshot only-on-failure; always upload; tên riêng; 7 ngày |
| 3.11 Flaky/parallel | CI rerun 1 lần, xdist 2 worker; giải thích giới hạn tài nguyên và phân biệt lỗi site/dữ liệu |
| 3.12 Regression | Cùng test/assertion; đổi env + fixture cho BUGGY; job continue-on-error; local dùng site thật, CI Docker riêng |
| 3.13 Bug thật | BUG_REPORT có 9 lỗi độc lập và ảnh; gom trùng nguyên nhân; tách lỗi môi trường/test ban đầu |
| README | Thành viên, cài/chạy, bảng case đủ bước/input/mong đợi, badge, bằng chứng CI/Trace Viewer, khai báo AI |
| Vấn đáp | ON_TAP_VAN_DAP: kịch bản 10 phút, 30 câu giải thích, lệnh demo |

Số testcase là số lượt pytest sau parametrize/Examples. Không cộng hai test cùng một bug thành hai lỗi nghiệp vụ. Kết quả thực chạy xem KET_QUA_KIEM_THU và CI, không suy ra chỉ từ sự hiện diện của file.

Nhóm đã có Lý Thành Long (23IT145) và Le Van Cam (23IT156, lớp 23SE3). Yêu cầu mọi người có commit cần chính từng thành viên thực hiện; ghi tên và phân công dự kiến chưa thay thế đóng góp thật.
