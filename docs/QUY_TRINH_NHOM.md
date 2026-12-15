# Làm việc nhóm và nộp bài

Nhóm gồm hai thành viên:

| Thành viên | MSSV | Lớp | GitHub |
|---|---|---|---|
| Lý Thành Long | 23IT145 | — | [thanhlong205](https://github.com/thanhlong205) |
| Le Van Cam | 23IT156 | 23SE3 | [CamLeVan](https://github.com/CamLeVan) |

Thông tin MSSV và lớp do thành viên nhóm cung cấp. Đề yêu cầu mỗi người có đóng góp và commit thật.

## Phân công đề xuất

| Người | Phần việc | Việc cần làm trước thi |
|---|---|---|
| Lý Thành Long – 23IT145 | Nền tảng POM, fixture, UI và tích hợp CI | Hiểu toàn bộ code đã commit dưới tài khoản mình |
| Le Van Cam – 23IT156 | Dự kiến: đọc, chạy và cải thiện API/BDD | Tự thực hiện thay đổi có ý nghĩa, commit bằng CamLeVan và giải thích code khi vấn đáp |

Phân công chỉ được coi là hoàn thành khi người nhận đã làm và có lịch sử commit thật.

## Phần Cam cần thực hiện

1. Cài và chạy `pytest tests/api --browser chromium`, rồi `pytest tests/bdd --browser chromium`.
2. Đọc `tests/api/test_api.py` và `tests/bdd/step_defs/test_purchase.py`; hiểu token, fixture và Scenario Outline.
3. Bổ sung một test API lấy chi tiết sản phẩm: lấy ID từ danh sách hiện tại, gọi GET chi tiết rồi kiểm tra tên/giá đúng với sản phẩm đã chọn. Không dùng ID cố định.
4. Chạy test mới trên PROD và BUGGY, cập nhật bảng test case và số liệu theo kết quả thực tế.
5. Commit từ tài khoản CamLeVan, tạo PR, đợi CI đạt rồi merge. Đây là phần việc dự kiến, chưa ghi nhận là đã hoàn thành.

## Quy trình cho mỗi thành viên

```bash
git clone https://github.com/thanhlong205/toolshop-automatic-LTL.git
cd toolshop-automatic-LTL
git switch -c ten-thanh-vien/noi-dung
# Đọc và cải thiện phần việc của mình, chạy test liên quan.
git add ten-file-da-sua
git commit -m "Mô tả ngắn bằng tiếng Việt"
git push -u origin ten-thanh-vien/noi-dung
```

Tạo PR vào main, mô tả thay đổi và test đã chạy. Đợi quality và ba job PROD xanh rồi merge. Không dùng tài khoản/email của người khác để tạo lịch sử đóng góp.

Cam cần quyền ghi repo để push nhánh riêng. Nếu chưa có quyền, có thể fork repo bằng tài khoản CamLeVan rồi gửi PR từ fork; các lệnh push phải trỏ đến repo mà Cam có quyền ghi.

## Trước khi nộp

- Kiểm tra lại tên, MSSV, lớp và cập nhật công việc thực tế của hai thành viên trong README.
- Mỗi người có commit, tự mở được code mình làm và giải thích fixture/locator/assertion.
- Repo công khai, main được bảo vệ, có ít nhất ba PR merged kèm kết quả CI.
- Chạy lại CI và tải artifact trước khi bằng chứng hết hạn.
- Đọc BUG_REPORT, trình bày tối thiểu năm lỗi độc lập kèm ảnh/trace.
- Kiểm tra mục AI trong README; ghi đúng phần đã được hỗ trợ.
- Nộp link repo và chuẩn bị 10 phút trình bày + 10 phút hỏi đáp theo đề.
