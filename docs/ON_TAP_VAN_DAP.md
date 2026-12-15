# Ôn vấn đáp – Nhóm Toolshop

Đọc và tự chạy từng phần trước buổi thi. Các câu dưới đây là gợi ý để hiểu code.

Nếu chưa quen mở file và đọc test, bắt đầu từ [Thực hành demo và giải thích code](THUC_HANH_DEMO_VA_VAN_DAP.md): có lệnh demo Docker riêng, vị trí từng file/dòng và mẫu trả lời test kiểm tra gì, vì sao dùng locator, PASS/FAIL dựa vào đâu.

Thành viên: **Lý Thành Long – 23IT145** và **Le Van Cam – 23IT156, lớp 23SE3**. Dự kiến Long trình bày POM/fixture/UI/CI; Cam trình bày API/BDD và phần code Cam tự bổ sung. Mỗi người cần hiểu toàn bộ luồng và giải thích được code trong commit của mình.

## Kịch bản trình bày 10 phút

| Thời gian | Nội dung | File mở để giải thích |
|---|---|---|
| 0–1 phút | Mục tiêu và 2 môi trường | README, `.env.example`, `.env.buggy.example` |
| 1–3 phút | Cấu trúc POM, locator và assertion | `pages/catalog_page.py`, `tests/ui/test_catalog.py` |
| 3–4 phút | Fixture tài khoản riêng và đăng nhập một lần | `conftest.py` |
| 4–5 phút | Parametrize và dữ liệu JSON | `data/search_cases.json` |
| 5–6 phút | API token, schema và 4xx | `tests/api/test_api.py` |
| 6–7 phút | Mock ảnh/danh sách và BDD mua hàng | `tests/ui/test_mocking.py`, `tests/bdd/` |
| 7–9 phút | CI ba trình duyệt, mở report/trace; đối chiếu lỗi BUGGY | GitHub Actions, `docs/BUG_REPORT.md` |
| 9–10 phút | Vai trò thành viên, AI hỗ trợ và kết luận kết quả chạy | GitHub commits, README |

## Câu hỏi thường gặp

1. **Vì sao dùng POM?** Mỗi lớp gom locator và thao tác của một trang. Khi giao diện đổi, sửa tại một chỗ; test tập trung mô tả hành vi.
2. **Vì sao không assert trong Page Object?** Cùng một thao tác có thể phục vụ nhiều kịch bản. Kết quả mong đợi thuộc test và step Then.
3. **Locator nào được ưu tiên?** `get_by_test_id`, role, label/placeholder, CSS. `data-test` được đăng ký trong fixture session; không có tùy chọn này trong pytest.ini.
4. **Vì sao dùng CSS trong vài chỗ?** Slider, footer cũ, nút xóa giỏ và input password không có test ID phù hợp. Selector dùng cấu trúc/thuộc tính ổn định và được khai báo ở lớp trang.
5. **Browser, context, page khác nhau thế nào?** Browser là tiến trình trình duyệt; context có cookie và storage riêng; page là một tab trong context.
6. **Fixture session/function?** Session dùng chung cấu hình, tài khoản và đăng nhập trong một worker; function tạo context mới cho từng test để không dùng chung giỏ hàng.
7. **Đăng nhập một lần nghĩa là gì khi dùng xdist?** Mỗi worker là tiến trình độc lập nên có fixture session riêng. Mỗi worker đăng nhập một lần, không phải toàn bộ máy chỉ có một lần đăng nhập.
8. **storage_state lưu gì?** Cookie và localStorage. Không lưu sessionStorage; fixture xuất thêm sessionStorage và nạp bằng `add_init_script` ở đúng origin cho BUGGY.
9. **Vì sao không đưa cart vào storage_state?** File được lưu ngay sau đăng nhập, trước thao tác mua hàng. Mỗi context mới bắt đầu với giỏ riêng.
10. **Vì sao tự tạo tài khoản?** Tránh ảnh hưởng tài khoản cả lớp và tránh phụ thuộc dữ liệu người khác. Email có phần ngẫu nhiên sinh bằng `secrets.token_hex`; mật khẩu có chữ hoa/thường/số/ký tự đặc biệt và phần bí mật ngẫu nhiên.
11. **APIRequestContext là gì?** HTTP client của Playwright. Fixture `api` không có token; `auth_api` có Bearer token. Không dùng thư viện requests.
12. **Vì sao cần Accept JSON?** Để API trả lỗi dạng JSON, tránh chuyển hướng HTML khi chưa xác thực.
13. **Test schema kiểm tra gì?** `data` là list, `total` là int dương, sản phẩm có ID chuỗi hoặc số, tên chuỗi và giá số dương. Không buộc ID PROD giống BUGGY.
14. **401, 422, 500 nghĩa là gì?** 401 chưa xác thực; 422 dữ liệu không hợp lệ; 500 lỗi phía server.
15. **Auto-wait có thay sleep không?** Locator tự chờ thao tác được; `expect` thử lại assertion trong timeout. Chờ response đồng bộ thao tác với request tương ứng. Không dùng thời gian ngủ cố định để đợi phần tử.
16. **Vì sao kiểm tra giá bằng Decimal?** Tránh sai số biểu diễn số thực trong phép nhân tiền.
17. **Parametrize là gì?** Một hàm test chạy nhiều bộ dữ liệu. Tìm kiếm đọc JSON; sắp xếp, hồ sơ và số lượng dùng danh sách trong code.
18. **Marker dùng làm gì?** Gắn nhóm nghiệp vụ; `pytest -m smoke` lọc các test quan trọng. `--strict-markers` báo lỗi marker viết nhầm.
19. **route.abort và route.fulfill?** Abort chặn tài nguyên thật; fulfill trả response do test tạo. Đăng ký route trước navigation để không bỏ lỡ request.
20. **Mock có chứng minh server đúng không?** Mock kiểm tra cách UI phản ứng với dữ liệu/tình huống đã kiểm soát. Test API và UI không mock kiểm chứng hệ thống thật.
21. **Scenario Outline khác Scenario?** Outline lấy từng dòng Examples làm một lượt chạy. Given chuẩn bị, When thao tác, Then kiểm chứng. Step gọi lại POM.
22. **Vì sao CI dùng Docker?** Website công khai có Cloudflare. Runner kiểm thử bản Toolshop chính thức tự dựng; file revision khóa SHA để các lần chạy dùng cùng mã nguồn.
23. **Vì sao dùng ba trình duyệt?** Chromium, Firefox và WebKit có engine khác nhau; cùng hành vi phải hoạt động trên cả ba.
24. **Vì sao fail-fast false?** Một trình duyệt lỗi vẫn cho hai trình duyệt còn lại chạy để thu đủ bằng chứng.
25. **Vì sao `-n 2` trong CI?** Runner có tài nguyên giới hạn. Hai worker rút ngắn thời gian nhưng giảm tranh chấp CPU/RAM và số request đồng thời; máy cá nhân chọn theo cấu hình máy.
26. **Rerun một lần có che lỗi không?** Chỉ giảm ảnh hưởng lỗi mạng nhất thời. Test lỗi ổn định vẫn đỏ. Cần xem báo cáo rerun, trace và log để tìm nguyên nhân; không tăng rerun tùy tiện.
27. **Vì sao retain-on-failure/only-on-failure?** Giảm dung lượng; giữ chứng cứ khi lỗi. Artifact có tên theo môi trường/trình duyệt, lưu 7 ngày, luôn upload kể cả test fail.
28. **Vì sao job BUGGY được continue-on-error?** Bộ test tốt được kỳ vọng phát hiện lỗi tại đây; không làm job PROD thất bại. Phải mở báo cáo BUGGY để xem lỗi thật, không chỉ nhìn huy hiệu tổng.
29. **Khi nào một bug được tính điểm?** Cùng test xanh PROD, đỏ BUGGY, mô tả được hành vi sai và có ảnh/trace. Cùng một lỗi làm nhiều test đỏ chỉ tính một lỗi.
30. **AI hỗ trợ gì?** Thiết kế khung, viết và rà soát test, cấu hình CI, tài liệu. Sinh viên cần giải thích từng dòng trong commit và tự demo lại các lỗi.

## Demo nhanh

```bash
bash scripts/demo.sh up
bash scripts/demo.sh cart
bash scripts/demo.sh smoke
bash scripts/demo.sh api
bash scripts/demo.sh bdd
.venv/bin/playwright show-trace đường-dẫn-tới-trace.zip
```

Các lệnh `demo.sh` luôn chọn PROD Docker localhost, chuẩn bị kho thật bằng `up`/`stock`. Bộ test trên website công cộng phụ thuộc dữ liệu kho dùng chung. Dùng bằng chứng BUGGY đã tải khi trình bày lỗi, hoặc chạy BUGGY riêng theo README; không gọi bản ghi cũ là kết quả chạy mới.

Mở tab Actions trước buổi thi, tải artifact mới và giải nén sẵn. Artifact CI chỉ lưu 7 ngày; nếu hết hạn thì chạy workflow_dispatch để tạo lại. Tài khoản test và file báo cáo được tạo tự động, không commit `.env` hay trạng thái đăng nhập.
