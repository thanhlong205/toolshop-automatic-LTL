# Làm việc nhóm và nộp bài

Thông tin hiện được cung cấp: **Lý Thành Long – 23IT145**, GitHub `thanhlong205`.
Đề yêu cầu nhóm 2–3 người. Cần bổ sung thành viên thật trước khi nộp; không tự điền tên hoặc tạo commit thay người khác.

## Phân công đề xuất

| Người | Phần việc | Việc cần làm trước thi |
|---|---|---|
| Lý Thành Long – 23IT145 | Nền tảng POM, fixture, UI và tích hợp CI | Hiểu toàn bộ code đã commit dưới tài khoản mình |
| Thành viên thứ hai, chờ thông tin | Đọc, chạy và cải thiện API/BDD | Tự commit thay đổi có ý nghĩa từ tài khoản GitHub của mình |
| Thành viên thứ ba nếu có | Regression, bằng chứng, tài liệu | Tự tái hiện lỗi và commit tài liệu/kết quả thực tế |

Phân công chỉ được coi là hoàn thành khi người nhận đã làm và có lịch sử commit thật.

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

## Trước khi nộp

- Điền đủ 2–3 người, MSSV và công việc thực tế trong README.
- Mỗi người có commit, tự mở được code mình làm và giải thích fixture/locator/assertion.
- Repo công khai, main được bảo vệ, có ít nhất ba PR merged kèm kết quả CI.
- Chạy lại CI và tải artifact trước khi bằng chứng hết hạn.
- Đọc BUG_REPORT, trình bày tối thiểu năm lỗi độc lập kèm ảnh/trace.
- Kiểm tra mục AI trong README; ghi đúng phần đã được hỗ trợ.
- Nộp link repo và chuẩn bị 10 phút trình bày + 10 phút hỏi đáp theo đề.
